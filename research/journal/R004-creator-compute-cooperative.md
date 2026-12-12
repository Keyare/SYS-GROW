# R004 — Creator compute cooperative and portable batch jobs
2026-12-12 Pacific; GPT-6.2 via Keyare. Targeted distributed-computing screen, not divergent ideation cycle. No live jobs, wallets, funds, outreach, private data, Sentry applications or deployment.

## Problem and competition
Purposive Reddit complaints about GPU rental cost, slow multi-host inference and fragmented GPU utilization are anecdotes, not market measurements. Akash advertises GPU bid averages USD0.16–2.73/hour Dec11; Salad advertises from USD0.015/h (not necessarily same hardware, availability or SLA); Vast and Golem already market compute. SheepIt already exchanges Blender render contributions. BOINC Central offers independent researchers free high-throughput compute, excludes sensitive inputs, not low latency. AudioGridder already distributes VST processing, ComfyUI-Distributed already orchestrates local/cloud workers, llama.cpp RPC distributes model inference (trusted network only), SkyPilot handles cloud failover. World Compute proposes reciprocal general-purpose credits using a threshold-signed replicated log rather than blockchain; README explicitly reports unverified cross-machine firewall traversal and no installable artifact as of its April status. This is strong conceptual prior art, not proof of mature service. Generic GPU market, local cluster and credit-exchange clone rejected as differentiated.

## Narrow candidate
A local-first desktop workbench for independent creators: connect owned/trusted machines, queue offline separable jobs (e.g. open model image generations, deterministic audio analysis, public research parameter sweeps), optional independent cooperative compute exchange across studios. One desktop queue and application integrations, pause/resume and local resource limits, cached licensed model weights, predictable completion, no token requirement. Trusted devices only for sensitive recordings and source code. External jobs require explicitly public/consented inputs, sandbox isolation, no host credentials or unrestricted code, authorized model/software licenses, failover, input/output validation and human approval. Not a claim of secure private remote execution. No realtime DSP or WAN model sharding assumption. Existing tools cover much of this; potential gap is interoperable reciprocity between independently administered groups, not raw hardware. Chain only if portable accepted work credits and independent settlement across multiple mutually distrustful operators are demonstrably required; compare signed replicated clearing (World Compute), conventional scheduling, Golem and other chains. No transferable token or real escrow proposed.

## Verification and arithmetic
Prime Intellect July 10 2025 reports 1253 contributing GPUs, four million reasoning traces and 25x cheaper median TOPLOC verification cost vs replay across models; provider-reported sampled method, not a general soundness guarantee. Ethereum Foundation recent technical review search snippet reports SASH Llama3.1 8B experiment ~1160 GPU-seconds per further response, 845–902 s CPU verification, 3.9 GB proof. Direct page extraction unavailable; provisional snippet evidence, not comparable to TOPLOC and not used for cost inference. Full proof verification can be costly and proves specified computation, not correct factual answer. Existing Gensyn also targets verifiable distributed ML; no first-mover claim.

Hypothesis: pre-cached independent workloads may benefit from multiple machines while model transfer may erase gains. Before execution choose hypothetical 12 independent ten-minute jobs, four equally capable workers, 10 GB model transfer per worker, four effective link rates; measure idealized wall time and illustrative energy. Five deterministic assertions executed; local 120min, ideal cached 30min; uncached at 10Mbps ~163.33min, 100Mbps ~43.33min. Assumes concurrent independent effective link rates, no shared uplink contention or output transfer, setup or failures. Illustrative 250W at USD0.12/kWh costs USD0.03/h in electricity alone, not a real tariff or comparable cloud quote. No actual workloads, prices or performance measured. Stop after four transfer rates, three power cases and five assertions. No chain advantage from parallelism itself.

## Syscoin fit and next gate
Released Geth pinned 73b431a9e695948ab6b2c483641e0b350a13972c contracts.go:1212–1226 confirms native data hash membership, not proof of successful compute; previous audit identifies consistency blocker. Core pinned master de30f6155497c33010697a61bc6f8797789a5491 transaction.h:69–74 2MiB blob, nominal six-hour expiry; not model storage or job-output archive. zkSYS pinned V32 plan 58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e draft. Geth PR49 previous audit reported private rollup proof reference, not generic GPU proof or production activation. Spot checks only; no complete upstream refresh or runtime test. Prior four SYS-GROW CI success. Candidate useful only if users need interoperable independent compute pools, not merely local parallelism. Before further work define a deterministic public batch with known correctness; compare existing desktop tools, signed receipts and cross-provider settlement on cost per accepted result, time, energy, failure recovery, security and integration. Require genuine recurring need and independently reproduced >=20% lifecycle cost or >=30% integration effort improvement or critical unmet requirement. Analyst-selected gates. Keep music provenance and other ideas; no distinctive Syscoin advantage demonstrated.

## Sources
- https://salad.com/pricing/
- https://akash.network/pricing/gpus/
- https://vast.ai/
- https://docs.golem.network/docs/providers
- https://www.sheepit-renderfarm.com/
- https://docs.gensyn.ai/
- https://www.primeintellect.ai/blog/synthetic-2-release
- https://ai.ethereum.foundation/blog/inference-proofs-technical-review
- https://github.com/ContextLab/world-compute
- https://boinc.berkeley.edu/central/scientist.php
- https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md
- https://audiogridder.com/
- https://github.com/robertvoy/ComfyUI-Distributed
- https://docs.skypilot.ai/en/latest/examples/auto-failover.html
- https://github.com/nix-community/trustix
- https://www.reddit.com/r/LocalLLaMA/comments/1t0mki5/what_in_tarnation_is_going_on_with_the_cost_of/
- https://www.reddit.com/r/LocalLLM/comments/1whr51f/can_i_use_distributed_inference_through_two/
- https://www.reddit.com/r/StableDiffusion/comments/1qz3n7v/comfyuidistributed_vs_comfyuimultigpu_which_one/
- https://github.com/syscoin/go-ethereum/blob/73b431a9e695948ab6b2c483641e0b350a13972c/core/vm/contracts.go#L1212-L1226
- https://github.com/syscoin/syscoin/blob/de30f6155497c33010697a61bc6f8797789a5491/src/primitives/transaction.h#L69-L74
- https://github.com/syscoin/zksync-os-server/blob/58c4e54d39bc2edb0ad36faf1bd7b1e054e96f3e/docs/audits/syscoin-v32-mainnet-deployment-plan.md
- https://github.com/syscoin/go-ethereum/pull/49
