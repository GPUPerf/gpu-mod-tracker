# GPU-Mod-Rangliste

_Automatisch generiert · Stand 2026-12-21_

> Täglich aktualisiert aus Reddit/RSS-Recherche + AI-Einordnung. `confirmed` = belegt, `unconfirmed` = Behauptung, nicht unabhängig verifiziert.

## Karten: Mods vs. Stock

| Karte | Variante | Speicher | GB | Mod-Methode | Reversibel | Werkstatt (1–5) | Stand |
|---|---|---|---|---|---|---|---|
| RTX 2080 Ti 22GB | mod | GDDR6 | 22.0 | Chip-Swap 1GB->2GB + Strap | True | 5 | 2026-12-14 |
| CMP 170HX 64GB Unlock | mod | HBM2e | 64.0 | Software (cmpunlocker) | True | 4 | 2026-11-24 |
| GTX 970 8GB | mod | GDDR5 | 8.0 | Chip-Swap + Strap-Widerstand (2x22k in Serie = Strap 7), kein BIOS-Flash | True | 4 | 2026-12-07 |
| RTX 4090 48GB | mod | GDDR6X | 48.0 | Die-Transplantation auf Clamshell-PCB + BIOS | False | 3 | 2026-11-24 |
| CMP 170HX 10GB -> A100 40GB VBIOS | mod | HBM2e | 40.0 | RIR-Fuse-Burn (SMs bis 128) + A100-40GB-VBIOS | False | 2 | 2026-12-14 |
| CMP 170HX 80GB Voltage-Glitch | mod | HBM2e | 80.0 | Voltage Fault Injection beim Boot (ga100vfi, MCU) + Fuse-Programmierung | False | 2 | 2026-12-07 |
| RTX 5090 96GB | mod | GDDR7 | 96.0 | PCB-Tausch + Custom-BIOS | False | 2 | 2026-11-24 |
| CMP 170HX | stock | HBM2e | 8.0 |  |  |  | 2026-11-24 |
| GTX 970 | stock | GDDR5 | 4.0 |  |  |  | 2026-12-07 |
| RTX 2080 Ti | stock | GDDR6 | 11.0 |  |  |  | 2026-12-14 |
| RTX 4090 | stock | GDDR6X | 24.0 |  |  |  | 2026-11-24 |
| RTX 5090 | stock | GDDR7 | 32.0 |  |  |  | 2026-11-24 |

## SOP- & Tool-Register

| Typ | Karte/Mod | Schwierigkeit | Status | Quelle |
|---|---|---|---|---|
| sop | BIOS-Flash Mining->Standard | mittel | ausgereift |  |
| sop | CMP 170HX VRAM+Compute (SW) | niedrig | belegt | [Link](https://github.com/d3dx9/cmpunlocker) |
| sop | RTX 3070 -> 16GB VRAM | sehr hoch | belegt | [Link](https://www.tomshardware.com/news/16gb-rtx-3070-mod) |
| sop | GeForce Compute-Unlock (RTX 20/30/40) | mittel | experimentell | [Link](https://github.com/Zagitta/gpu-unlock) |
| sop | CMP 170HX 80GB Hardware-Glitch | sehr hoch | unbelegt | [Link](https://hothardware.com/news/8-hack-unleashes-80gb-in-nvidias-8gb-mining-gpu-to-beat-an-a100) |
| sop | Video-SOP saPvIIPP1cE |  | zu-sichten | [Link](https://www.youtube.com/watch?v=saPvIIPP1cE) |
| tool | BIOS-Flash-Assistent |  | roadmap |  |
| tool | LLM/AI-Diagnoseassistent |  | roadmap |  |
| tool | Monitoring & Diagnose |  | roadmap |  |
| tool | OC/UV-Profilmanager (Linux) |  | roadmap |  |
| tool | Unlock-Manager (GUI/CLI) |  | roadmap |  |

## Neueste Funde (letzte 30 Tage)

| Datum | Kategorie | Titel | Beleg | Quelle |
|---|---|---|---|---|
| 2026-12-14 | unlock | CMP 170HX 10GB auf A100-40GB-VBIOS umgestellt (cmp.wiki, Einzelbericht… | unconfirmed | [Link](https://cmp.wiki/wiki/Unlocks) |
| 2026-12-14 | repair-tool | darkmaniac7 cmp170hx-8gb-vfi-tools: Pico-2-Glitch-Bench ohne Löten (MI… | confirmed | [Link](https://github.com/darkmaniac7/cmp170hx-8gb-vfi-tools) |
| 2026-12-14 | new-gpu | Huang bestätigt Abfluss von NVIDIA-Chips nach China, neue Eigentums-Po… | confirmed | [Link](https://www.vlsi.kr/en/weekly-silicon-2026-12-13-en/) |
| 2026-12-14 | vram-mod | GTX 970 8GB: Tom's Hardware bestätigt Strap-Mod (Folgeberichte) | confirmed | [Link](https://www.tomshardware.com/video-games/retro-gaming/redditor-doubles-a-usd30-geforce-gtx-970-to-8gb-of-vram-with-a-philips-clothes-iron-soldering-a-single-resistor-unlocks-nvidias-built-in-vbios-profile) |
| 2026-12-07 | vram-mod | GTX 970 8GB per Chip-Swap + Strap, ohne BIOS | confirmed | [Link](https://wccftech.com/modder-upgrades-nvidia-gtx-970-to-8gb-vram-using-clothes-iron/) |
| 2026-12-07 | vram-mod | GPU Lab (Michigan) 4090-48GB-Umbau als Dienstleistung 1699$ | confirmed | [Link](https://shiftdelete.net/en/gpu-lab-rtx-4090-48gb-vram-upgrade) |
| 2026-12-07 | listing | RTX 4090 48GB EU-Angebot 4500€ netto | confirmed | [Link](https://nodexservers.com/rtx-4090-48gb/) |
| 2026-12-07 | unlock | CMP 170HX 80GB Voltage-Glitch dokumentiert (ga100vfi, 9/10 Karten) | confirmed | [Link](https://www.pcmasters.net/news/133716980-new-cmp-170hx-unlock-now-available-with-a-full-80-gb-of-hbm.html) |
| 2026-12-07 | new-gpu | RTX 60 Rubin: vier Gaming-Dies GR202-206 (Kopite7kimi) | unconfirmed | [Link](https://windowsforum.com/news/nvidia-geforce-rtx-60-rubin-leak-suggests-four-gpu-dies-but-no-launch-date.454763/) |
| 2026-12-07 | new-gpu | Moore Threads Lushan: VRAM-Rekord angekündigt, Reveal 29.12. | unconfirmed | [Link](https://magica.com/news/moore-threads-lushan-gpu-vram-december-reveal) |
| 2026-12-07 | listing | RTX 5090 Straßenpreis ~7000$ (GDDR7-Knappheit) | confirmed | [Link](https://videocardprices.com/card/nvidia-rtx-5090/) |
| 2026-11-24 | listing | RTX 5090 96GB Alibaba 3888$ | unconfirmed | [Link](https://www.tomshardware.com/pc-components/gpus/china-modified-nvidia-rtx-5090-with-massive-96gb-of-memory-appears-on-alibaba-for-less-than-usd4-000-3x-more-vram-at-65-percent-the-cost-of-the-original) |
| 2026-11-24 | vram-mod | RTX 5090 64/96GB bestätigt | confirmed | [Link](https://www.tweaktown.com/news/114444/rtx-5090-with-64gb-and-96gb-vram-confirmed-by-us-gpu-repair-tech/index.html) |
| 2026-11-24 | unlock | CMP 170HX Preisanstieg >1000$ | confirmed | [Link](https://wccftech.com/nvidia-cmp-170hx-8-10-gb-prices-explode-over-1000-usd-as-tool-unlocks-hidden-64-80gb-vram/) |
| 2026-11-24 | unlock | cmpunlocker-Forks | unconfirmed | [Link](https://github.com/RJMultiDev/cmpunlocker) |
| 2026-11-24 | vram-mod | RTX 4090 48GB Blower-Teardown | confirmed | [Link](https://www.tomshardware.com/pc-components/gpus/blower-style-rtx-4090-48gb-teardown-reveals-dual-sided-memory-configuration-pcb-design-echoes-the-rtx-3090) |
| 2026-11-24 | listing | RTX 4090 48GB Wasserkühlung 3200€ | confirmed | [Link](https://www.pcgameshardware.de/Geforce-RTX-4090-Grafikkarte-279170/News/48-GiByte-und-Wasserkuehlung-fuer-3200-Euro-1468786/) |
| 2026-11-24 | new-gpu | NVIDIA Rubin HPC SC26 | confirmed | [Link](https://www.tomshardware.com/pc-components/gpus/nvidia-announces-rubin-hpc-gpu-with-record-number-of-cuda-cores-at-supercomputing-2026-new-chip-accelerates-agentic-hpc-workloads-arrives-in-2028) |
| 2026-11-24 | new-gpu | AMD GFX13 Kernel-Patches | confirmed | [Link](https://www.pcgamer.com/hardware/graphics-cards/amds-next-gen-gpu-architecture-has-appeared-in-new-linux-kernel-patches-as-gfx13-updates-roll-out/) |
| 2026-11-24 | new-gpu | Intel 480GB D-Series | unconfirmed | [Link](https://shattered.io/intel-480gb-gpu-d-series-vs-nvidia-amd-2026/) |

## Preis pro GB VRAM (letzte Beobachtung)

| Karte | Variante | GB | Preis | Währung | Preis/GB | Stand | Beleg |
|---|---|---|---|---|---|---|---|
| GTX 970 8GB | mod | 8.0 | 70.0 | USD | 8.75 | 2026-12-07 | confirmed |
| CMP 170HX 64GB Unlock | mod | 64.0 | 1000.0 | USD | 15.63 | 2026-11-24 | confirmed |
| RTX 2080 Ti 22GB | mod | 22.0 | 500.0 | USD | 22.73 | 2026-12-14 | confirmed |
| RTX 4090 48GB | mod | 48.0 | 1699.0 | USD | 35.4 | 2026-12-07 | confirmed |
| RTX 5090 96GB | mod | 96.0 | 3888.0 | USD | 40.5 | 2026-11-24 | unconfirmed |
| RTX 4090 | stock | 24.0 | 3000.0 | USD | 125.0 | 2026-12-14 | confirmed |
| RTX 5090 | stock | 32.0 | 6499.99 | USD | 203.12 | 2026-12-14 | confirmed |
