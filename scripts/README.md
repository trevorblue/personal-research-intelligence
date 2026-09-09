# Scripts

Utility scripts for setup, data processing, and maintenance. Anything here should
be reproducible — it builds local state from code, it does not ship data.

```
scripts/
├── setup.sh              # zero-to-running: venv + deps + Qdrant + n8n
├── setup_qdrant.sh       # start only Qdrant in Docker            (optional)
├── setup_n8n.sh          # start only n8n in Docker               (optional)
├── seed_vectors.py       # embed + upsert documents to Qdrant     (Phase 2+)
├── reset_vectors.py      # wipe and rebuild the vector DB         (Phase 2+)
└── seed_evaluation.py    # populate the evaluation dataset        (Phase 2+)
```

For how these fit into team workflow, see [../docs/collaboration.md](../docs/collaboration.md).
