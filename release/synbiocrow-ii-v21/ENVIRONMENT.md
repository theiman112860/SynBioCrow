# Runtime and reference provenance

Freeze regression run: Python 3.12.16, Linux-6.18.64-x86_64-with-glibc2.41. These are the packages in the regression environment. Native processes use their own recorded environments.

| Package | Version |
| --- | --- |
| rdkit | 2026.9.3 |
| requests | 2.34.2 |
| biopython | 1.88 |
| sbol2 | 1.4.1 |
| rdflib | 7.6.0 |
| cobra | 0.30.0 |
| python-libsbml | 5.22.0 |
| optlang | 1.9.1 |
| swiglpk | 5.0.13 |
| numpy | 2.3.5 |
| pandas | 2.2.3 |
| networkx | 3.7 |
| matplotlib | 3.10.8 |

## Enabled V18–V20 biochemical engines

| Engine | Frozen native profile |
| --- | --- |
| DORAnet | 0.5.7a1, one retro generation, JN3604IMT. SynBioCrow native adapter commit e2b5b6dc783c2c44b45365a5df424df95fad6704. |
| RetroBioCat2 | Upstream commit c5f32561b1ed99d0701a6dbb472dc448d6c082e8. Pinned Python 3.11 environment in the captured notebook. |
| RetroPath2 | Standalone 1.0.0-alpha CLI, RR02 rules from Zenodo record 5828017, diameters 2 and 4, cap 4,500 rules. |

AiZynthFinder, ChemEnzyRetroPlanner, BioPKS and RetroTide are preserved historical adapters outside the scored local biochemical profile. Their embedded notebooks preserve upstream settings, run requirements and consent or license gates. See each original archive for actual process and native version receipts.

## Models and reference snapshots

| Asset | Version identity and byte pin |
| --- | --- |
| iML1515 | MG1655, assembly GCF_000005845.2, PMID 29020004. Verified uncompressed SBML SHA-256 9c772d44ca43350e40dc7ee86c7aa148796856be1eea45e5406c6df8f7dcde28. |
| iYO844 | B. subtilis 168, assembly GCF_000009045.1, PMID 17573341. Verified JSON gzip SHA-256 e9729973c155ac46d31ee478c968a7c9af7771229fccb64e36fc006ee9eecf8d. |
| BW25113 | Preserved paired-model and historical MIBK evidence. Historical uncompressed MIBK model SHA-256 c5445b7c2284ac3db3e9c267feaa0805fb22ca430dc0c1096401a70a3cf6701d. |
| BiGG catalogue snapshot | SHA-256 9e329295f07e54771379a9f64614e42d2273876a268570994dba8734d7bba9db. Model names, strain assemblies and publication IDs were checked during the recorded simulations. |
| Rhea reaction structures | 37,338 rows in the pinned intact snapshot. SHA-256 2527ca690b774dec931fc509814c1b38f8fae95650cbccde3539e7bd6217ff54. |
| Rhea direction map | SHA-256 daeb374f4327c38808006613ca8bbef56d048f907a09ab9c55038baba2cf94f9. Mapping does not imply a verified physiological direction in the host. |
| Rhea EC map | SHA-256 738662df828e9a5eb850e1d3b3e9e2b9dabd741e7ac6321765881111c6a8beb7. |
| Rhea UniProt map | SHA-256 2f15e14aeb1a8b98e9e6a9bb654e244999e59063cd77bf04eed8965d7191d1c7. |
| ChEBI, PubChem, UniProtKB, NCBI, ENA and RIKEN | Live or cache-qualified hits are versioned by accession, exact provider URL and raw response receipts in the case archives. No global provider release version is inferred from response dates. |
