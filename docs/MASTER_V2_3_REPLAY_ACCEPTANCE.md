# Master V2.3 isolated replay gate

Current frozen source: [Master V2.2 candidate.1](https://github.com/theiman112860/SynBioCrow/releases/tag/synbiocrow-master-v2.2-candidate.1).

This branch develops a **read-only evidence replay** stage; it does not modify the six native engines, ChemEnzy submission/retrieval, or any frozen controller.

Acceptance requirements: original 216 baseline edges unchanged; 81 archived ChemEnzy routes; 9 admitted candidate edges; 225 merged candidate edges; zero certified pathways; identical source/input hashes yield a cache hit; interrupted stage resumes without native engine calls; corruption invalidates cache and replays scientific stage only. Native invocation count must always be zero in replay mode.

Status: local replay against archived 2026-11-29 baseline and remote retrieval inputs reproduced the 225-edge summary. Do not promote until interruption, cache corruption, and Colab recovery tests are recorded. The scientific integration remains a candidate, not certified.
