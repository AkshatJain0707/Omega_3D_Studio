# Security, Provenance, Licensing and Responsible Use

## Untrusted project content
Treat project scripts, downloaded assets, shader code, HTML, JSON, fonts and archives as untrusted. Inspect before execution. Use a virtual environment, least privilege, a disposable project directory and no secrets in environment files. Do not run shell commands embedded in asset metadata. Avoid unrestricted network access from render processes.

## Path safety
Resolve every input path against the project root. Reject traversal, absolute paths where not allowed, symlink escapes and output paths that overwrite source assets. Write temporary outputs to a dedicated directory. Use atomic rename for completed files.

## Asset provenance record
For each external asset capture: asset ID, title, creator, provider, canonical source URL, retrieval date, licence name/version, attribution text, allowed commercial use, modification permission, redistribution limits, model release/property release if relevant, and local checksum. A marketplace purchase does not automatically grant every redistribution right.

## Model and AI-generated assets
Check the model/provider's current terms, output rights, training-data disclosures where relevant, restrictions by geography, usage caps, attribution requirements and prohibited uses. Do not infer a commercial licence from a free tier. Keep a dated copy or link to the applicable terms and seek legal review for material commercial releases.

## Cultural and scientific responsibility
Credit living artists and cultural practitioners. Avoid misrepresenting a folk form as a generic aesthetic. For scientific content, cite primary datasets and label artistic exaggeration. Never invent a structure, mechanism, measurement or source accession.

## Release checklist
- no credentials or private paths in package
- licences and attributions included
- no unlicensed fonts/music/textures
- user-provided material used within stated permissions
- third-party scripts reviewed
- output metadata does not leak personal data
- all claims of testing and research trace to evidence
