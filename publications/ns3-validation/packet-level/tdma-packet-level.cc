/*
 * tdma-packet-level.cc: one TDMA cluster with real frames on ns-3 links.
 *
 * Unlike ../tdma-swarm-cluster.cc, nothing here computes a slot efficiency or a margin from a formula. Members put
 * frames on PointToPointNetDevice links; ns-3 serialises them at the link rate and delays them by the member's distance.
 * Every reported time is taken from frame arrivals.
 *
 *  - Star: members at random places within 500 km of the coordinator; one link each, delay = distance / c.
 *  - The coordinator has one receiver: two frames that overlap in time at the coordinator are both lost.
 *  - A member starts at its slot, off by its clock error, waits for acquisition (5 ms, or lognormal), then sends.
 *  - slotMode=grid: slot starts are fixed, as in real TDMA, so a slow acquisition can run into the next frame.
 *    slotMode=follow: each slot starts when the previous one has ended plus the guard time (no fixed grid).
 *  - Channel: a Gilbert-Elliott ErrorModel on each uplink, stepped once per cycle (or also per retry).
 *  - Retries: after the last slot, lost members send again in new slots, up to maxRetx rounds.
 *  - Then turnaround and two broadcast frames (512 B and 64 B). The cycle ends when the last member has the last one.
 *  - A cycle that ends after T_c is a deadline miss. Cycles are spaced 4 T_c apart so that one overrun cannot disturb
 *    the next cycle; channel states step per cycle, so the spacing does not change them.
 *
 * Shared with the paper's model, and so NOT tested here: frame sizes, code rate, guard and acquisition times, the
 * channel's loss numbers, and a free, instant way for members to learn that they must retry.
 */
#include "ns3/core-module.h"
#include "ns3/network-module.h"
#include "ns3/point-to-point-module.h"

#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <set>
#include <vector>

using namespace ns3;

class GilbertElliott : public ErrorModel
{
  public:
    static TypeId GetTypeId()
    {
        static TypeId tid = TypeId("GilbertElliott").SetParent<ErrorModel>().AddConstructor<GilbertElliott>();
        return tid;
    }

    void Set(double gb, double bg, double lossGood, double lossBad, int64_t stream)
    {
        m_gb = gb;
        m_bg = bg;
        m_lossGood = lossGood;
        m_lossBad = lossBad;
        m_rng = CreateObject<UniformRandomVariable>();
        m_rng->SetStream(stream);
        m_bad = m_rng->GetValue() < gb / (gb + bg);
    }

    void Step()
    {
        const double u = m_rng->GetValue();
        m_bad = m_bad ? u >= m_bg : u < m_gb;
    }

  private:
    bool DoCorrupt(Ptr<Packet>) override
    {
        return m_rng->GetValue() < (m_bad ? m_lossBad : m_lossGood);
    }

    void DoReset() override
    {
    }

    double m_gb{0}, m_bg{1}, m_lossGood{0}, m_lossBad{0};
    bool m_bad{false};
    Ptr<UniformRandomVariable> m_rng;
};

struct Params
{
    uint32_t nodes = 100;
    double rate = 35000, cycle = 10, codeRate = 0.875, guardMs = 4.7, acqMs = 5, acqSigma = 0.3, clockMs = 0.5;
    double radiusKm = 500, turnaroundMs = 2;
    uint32_t payload = 256, frameBits = 104, maxRetx = 0, cycles = 1000, run = 1;
    bool stochasticAcq = false, ge = false, stepPerRetry = false, header = false;
    double gb = 0.05, bg = 0.5, lossGood = 0.01, lossBad = 0.9;
    std::string slotMode = "grid", cyclesCsv, label;
};

class Cluster
{
  public:
    explicit Cluster(const Params& c)
        : m_c(c)
    {
        const uint32_t n = c.nodes - 1;
        m_coordinator = CreateObject<Node>();
        m_members.Create(n);
        m_place = CreateObject<UniformRandomVariable>();
        m_place->SetStream(1);
        m_clock = CreateObject<UniformRandomVariable>();
        m_clock->SetStream(2);
        m_acq = CreateObject<LogNormalRandomVariable>();
        m_acq->SetStream(3);
        m_acq->SetAttribute("Mu", DoubleValue(std::log(c.acqMs)));
        m_acq->SetAttribute("Sigma", DoubleValue(c.acqSigma));
        for (uint32_t i = 0; i < n; ++i)
        {
            PointToPointHelper link;
            link.SetDeviceAttribute("DataRate", DataRateValue(DataRate(static_cast<uint64_t>(c.rate))));
            // uniform in a sphere
            const double km = c.radiusKm * std::cbrt(m_place->GetValue());
            const Time delay = Seconds(km / 299792.458);
            link.SetChannelAttribute("Delay", TimeValue(delay));
            NetDeviceContainer d = link.Install(m_coordinator, m_members.Get(i));
            m_delay.push_back(delay);
            m_down.push_back(d.Get(0));
            m_up.push_back(d.Get(1));
            auto error = CreateObject<GilbertElliott>();
            error->Set(c.gb, c.bg, c.ge ? c.lossGood : 0, c.ge ? c.lossBad : 0, 100 + i);
            m_error.push_back(error);
            DynamicCast<PointToPointNetDevice>(d.Get(0))->SetReceiveErrorModel(error);
            // PhyRxEnd fires for frames that arrive intact, PhyRxDrop for frames the channel corrupted.
            d.Get(0)->TraceConnectWithoutContext("PhyRxEnd", MakeBoundCallback(&Cluster::Arrived, this, i, true));
            d.Get(0)->TraceConnectWithoutContext("PhyRxDrop", MakeBoundCallback(&Cluster::Arrived, this, i, false));
            d.Get(1)->TraceConnectWithoutContext("PhyRxEnd", MakeBoundCallback(&Cluster::DownlinkArrived, this));
        }
        // The slot grid the members are given. It is sized for the nominal frame and the nominal acquisition time.
        m_slot = Airtime(FrameBytes(c.payload)) + Seconds((c.guardMs + c.acqMs) / 1000);
    }

    void Run()
    {
        for (uint32_t k = 0; k < m_c.cycles; ++k)
        {
            Simulator::Schedule(Seconds(4.0 * m_c.cycle * k), &Cluster::StartCycle, this);
        }
        Simulator::Run();
    }

    void Report() const
    {
        const double n = m_gamma.size();
        double mean = 0, var = 0, margin = 0;
        for (double g : m_gamma)
        {
            mean += g / n;
        }
        for (double g : m_gamma)
        {
            var += (g - mean) * (g - mean) / std::max(1.0, n - 1);
        }
        for (double m : m_margin)
        {
            margin += m / n;
        }
        auto lost = m_lostFirst;
        std::sort(lost.begin(), lost.end());
        const double sent = n * (m_c.nodes - 1);
        if (m_c.header)
        {
            std::cout << "label,nodes,rate_bps,frame_bits,slot_mode,stochastic_acq,ge,max_retx,cycles,run,gamma_mean,"
                         "gamma_sd,gamma_ci95,ingress_ms_mean,margin_ms_mean,margin_ms_min,miss_rate,delivery_first,"
                         "delivery_final,collided_frames,lost_first_mean,lost_first_p95\n";
        }
        double lostMean = 0, ingress = 0;
        for (auto l : lost)
        {
            lostMean += l / n;
        }
        for (auto t : m_ingressMs)
        {
            ingress += t / n;
        }
        std::cout << m_c.label << ',' << m_c.nodes << ',' << m_c.rate << ',' << m_c.frameBits << ',' << m_c.slotMode
                  << ',' << m_c.stochasticAcq << ',' << m_c.ge << ',' << m_c.maxRetx << ',' << m_c.cycles << ','
                  << m_c.run << ',' << mean << ',' << std::sqrt(var) << ',' << 1.96 * std::sqrt(var / n) << ','
                  << ingress << ',' << margin << ',' << *std::min_element(m_margin.begin(), m_margin.end()) << ','
                  << m_misses / n << ',' << 1 - lostMean * n / sent << ',' << m_delivered / sent << ',' << m_collided
                  << ',' << lostMean << ',' << lost[static_cast<size_t>(std::ceil(0.95 * n)) - 1] << std::endl;
        if (!m_c.cyclesCsv.empty())
        {
            std::ofstream f(m_c.cyclesCsv);
            f << "cycle,lost_first,ingress_ms,gamma,margin_ms\n";
            for (size_t i = 0; i < m_gamma.size(); ++i)
            {
                f << i << ',' << m_lostFirst[i] << ',' << m_ingressMs[i] << ',' << m_gamma[i] << ',' << m_margin[i]
                  << '\n';
            }
        }
    }

  private:
    uint32_t FrameBytes(uint32_t payload) const
    {
        const double coded = std::ceil((payload * 8.0 + m_c.frameBits) / m_c.codeRate);
        return static_cast<uint32_t>(std::ceil(coded / 8.0)); // links carry whole bytes
    }

    Time Airtime(uint32_t bytes) const
    {
        return DataRate(static_cast<uint64_t>(m_c.rate)).CalculateBytesTxTime(bytes);
    }

    void SendFrame(Ptr<NetDevice> device, uint32_t bytes)
    {
        // The device adds a 2-byte PPP header, which stands for part of the frame overhead.
        const bool ok = device->Send(Create<Packet>(bytes - 2), device->GetBroadcast(), 0x0800);
        NS_ABORT_MSG_UNLESS(ok, "device refused a frame");
    }

    void StartCycle()
    {
        for (auto& e : m_error)
        {
            e->Step();
        }
        m_start = Simulator::Now();
        m_received.clear();
        m_round = 0;
        m_queue.clear();
        for (uint32_t i = 0; i < m_members.GetN(); ++i)
        {
            m_queue.push_back(i);
        }
        StartRound();
    }

    void StartRound()
    {
        m_arrivals.clear();
        m_pending = m_queue.size();
        m_roundStart = Simulator::Now();
        if (m_c.slotMode == "grid")
        {
            for (size_t s = 0; s < m_queue.size(); ++s)
            {
                Simulator::Schedule(m_slot * static_cast<int64_t>(s), &Cluster::StartSlot, this, m_queue[s]);
            }
            Simulator::Schedule(m_slot * static_cast<int64_t>(m_queue.size()), &Cluster::GridEnded, this);
        }
        else
        {
            m_next = 0;
            StartSlot(m_queue[m_next++]);
        }
    }

    void StartSlot(uint32_t member)
    {
        const double acq = m_c.stochasticAcq ? m_acq->GetValue() : m_c.acqMs;
        // clock error is one-sided in the schedule (0..2 clockMs) so that no member needs to act in the past
        const double clock = m_clock->GetValue(0, 2 * m_c.clockMs);
        Simulator::Schedule(Seconds((acq + clock) / 1000), &Cluster::SendFrame, this, m_up[member],
                            FrameBytes(m_c.payload));
    }

    struct Arrival
    {
        uint32_t member;
        Time begin, end;
        bool intact;
    };

    static void Arrived(Cluster* self, uint32_t member, bool intact, Ptr<const Packet>)
    {
        const Time now = Simulator::Now();
        self->m_arrivals.push_back({member, now - self->Airtime(self->FrameBytes(self->m_c.payload)), now, intact});
        if (--self->m_pending == 0 && self->m_c.slotMode == "grid" && self->m_gridOver)
        {
            self->EndRound();
        }
        else if (self->m_c.slotMode != "grid")
        {
            const Time guard = Seconds(self->m_c.guardMs / 1000) - self->m_delay[member];
            if (self->m_pending > 0)
            {
                Simulator::Schedule(std::max(guard, Time(0)), &Cluster::StartSlot, self,
                                    self->m_queue[self->m_next++]);
            }
            else
            {
                Simulator::Schedule(std::max(guard, Time(0)), &Cluster::EndRound, self);
            }
        }
    }

    void GridEnded()
    {
        m_gridOver = true;
        if (m_pending == 0)
        {
            EndRound();
        }
    }

    void EndRound()
    {
        m_gridOver = false;
        // One receiver: overlapping frames destroy each other.
        std::sort(m_arrivals.begin(), m_arrivals.end(), [](auto& a, auto& b) { return a.begin < b.begin; });
        std::vector<bool> hit(m_arrivals.size(), false);
        for (size_t i = 1; i < m_arrivals.size(); ++i)
        {
            if (m_arrivals[i].begin < m_arrivals[i - 1].end)
            {
                hit[i] = hit[i - 1] = true;
            }
        }
        for (size_t i = 0; i < m_arrivals.size(); ++i)
        {
            m_collided += hit[i];
            if (m_arrivals[i].intact && !hit[i])
            {
                m_received.insert(m_arrivals[i].member);
            }
        }
        const uint32_t n = m_members.GetN();
        if (m_round == 0)
        {
            const double seconds = (Simulator::Now() - m_start).GetSeconds();
            m_ingressMs.push_back(seconds * 1000);
            m_gamma.push_back(m_received.size() * m_c.payload * 8.0 / (m_c.rate * seconds));
            m_lostFirst.push_back(n - m_received.size());
        }
        if (m_round < m_c.maxRetx && m_received.size() < n)
        {
            ++m_round;
            m_queue.clear();
            for (uint32_t i = 0; i < n; ++i)
            {
                if (m_c.stepPerRetry)
                {
                    m_error[i]->Step(); // every member: stepping only the lost ones would favour recovery
                }
                if (!m_received.count(i))
                {
                    m_queue.push_back(i);
                }
            }
            StartRound();
            return;
        }
        m_delivered += m_received.size();
        const Time turnaround = Seconds(m_c.turnaroundMs / 1000);
        const Time gap = Seconds((m_c.guardMs + m_c.acqMs) / 1000);
        m_downPending = 2 * n;
        const Time second = turnaround + gap + Airtime(FrameBytes(512)) + gap;
        for (auto& d : m_down)
        {
            Simulator::Schedule(turnaround + gap, &Cluster::SendFrame, this, d, FrameBytes(512));
            Simulator::Schedule(second, &Cluster::SendFrame, this, d, FrameBytes(64));
        }
    }

    static void DownlinkArrived(Cluster* self, Ptr<const Packet>)
    {
        if (--self->m_downPending == 0)
        {
            const double margin = (self->m_c.cycle - (Simulator::Now() - self->m_start).GetSeconds()) * 1000;
            self->m_margin.push_back(margin);
            self->m_misses += margin < 0;
        }
    }

    Params m_c;
    Ptr<Node> m_coordinator;
    NodeContainer m_members;
    Ptr<UniformRandomVariable> m_place, m_clock;
    Ptr<LogNormalRandomVariable> m_acq;
    std::vector<Ptr<NetDevice>> m_up, m_down;
    std::vector<Ptr<GilbertElliott>> m_error;
    std::vector<Time> m_delay;
    Time m_slot, m_start, m_roundStart;
    std::vector<uint32_t> m_queue;
    std::vector<Arrival> m_arrivals;
    std::set<uint32_t> m_received;
    size_t m_pending{0}, m_next{0}, m_downPending{0};
    uint32_t m_round{0};
    bool m_gridOver{false};
    uint64_t m_collided{0}, m_delivered{0}, m_misses{0};
    std::vector<double> m_gamma, m_margin, m_ingressMs;
    std::vector<uint32_t> m_lostFirst;
};

int
main(int argc, char* argv[])
{
    Params c;
    CommandLine cmd(__FILE__);
    cmd.AddValue("nodes", "nodes in the cluster, coordinator included", c.nodes);
    cmd.AddValue("rate", "link rate, bit/s", c.rate);
    cmd.AddValue("frameBits", "frame overhead before coding, bits", c.frameBits);
    cmd.AddValue("slotMode", "grid or follow", c.slotMode);
    cmd.AddValue("stochasticAcq", "lognormal acquisition time", c.stochasticAcq);
    cmd.AddValue("acqMs", "acquisition time (median if lognormal), ms", c.acqMs);
    cmd.AddValue("acqSigma", "lognormal sigma", c.acqSigma);
    cmd.AddValue("guardMs", "guard time, ms", c.guardMs);
    cmd.AddValue("ge", "Gilbert-Elliott losses", c.ge);
    cmd.AddValue("maxRetx", "retry rounds", c.maxRetx);
    cmd.AddValue("stepPerRetry", "channel state steps before each retry", c.stepPerRetry);
    cmd.AddValue("cycles", "cycles", c.cycles);
    cmd.AddValue("run", "random run number", c.run);
    cmd.AddValue("label", "label for the output row", c.label);
    cmd.AddValue("header", "print the CSV header", c.header);
    cmd.AddValue("cyclesCsv", "write one row per cycle to this file", c.cyclesCsv);
    cmd.Parse(argc, argv);
    NS_ABORT_MSG_UNLESS(c.slotMode == "grid" || c.slotMode == "follow", "slotMode must be grid or follow");
    RngSeedManager::SetSeed(42);
    RngSeedManager::SetRun(c.run);
    Cluster cluster(c);
    cluster.Run();
    cluster.Report();
    Simulator::Destroy();
}
