# ns-3 runs for Paper 02

| Path | What it is |
|---|---|
| `packet-level/tdma-packet-level.cc` | The scenario to use. Real frames on `PointToPointNetDevice` links, one receiver at the coordinator, losses, retries. All times come from frame arrivals |
| `tdma-swarm-cluster.cc` and the other files here | The first scenario. It adds up slot times from the paper's formula on the ns-3 clock and sends nothing over a link, so agreement with the formula means nothing. It did not compile until 24 December 2026 (private `DoCorrupt` called from outside, `node.h` missing) |

## Run it

Tested with ns-3.46.1 on macOS (Apple clang 21). `ns-allinone-3.46.1.tar.bz2` from nsnam.org had SHA-256 `9aad39b45c3f8993ee224b2b7050315e53907fe658db53b9d8bfd0245f81bc2c`. CMake and Ninja from pip are enough.

```bash
cd <ns-3.46.1>
mkdir -p scratch/tdma-packet-level
cp <this folder>/packet-level/tdma-packet-level.cc scratch/tdma-packet-level/
./ns3 configure --build-profile=optimized --enable-modules="core;network;internet;point-to-point;flow-monitor;applications" -G Ninja
./ns3 build

cd <dyson-research>/publications/scripts
python run_ns3_tdma_study.py --binary <ns-3.46.1>/build/scratch/tdma-packet-level/ns3.46.1-tdma-packet-level-optimized
python analyse_ns3_tdma_study.py
python run_ns3_tdma_extra.py --binary <the same binary>   # slower acquisition, two rounds, other cluster sizes
```

The 266 runs take about 15 seconds on seven cores. Seeds are fixed. Results are in `publications/data/ns3-tdma/`; what they mean for the paper is in `publications/drafts/STATUS.md`.

To build the first scenario, copy it without its `CMakeLists.txt`, which ns-3.46 rejects.

## What the packet-level scenario assumes

Frame sizes, code rate, guard and acquisition times and loss probabilities are the paper's. Members learn for free that they must retry. There is no Doppler, orbital motion or interference between clusters.
