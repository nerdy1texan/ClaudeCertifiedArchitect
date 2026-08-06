# cca-training

Training/example project for working with `claude_agent_sdk`.

## Project structure

```
.
├── lib/                    # shared code, imported via sys.path by example scripts
│   ├── README.md
│   └── sdk_parser/         # human-readable formatting for SDK messages
│       ├── README.md
│       ├── __init__.py
│       └── formatter.py
└── hello_world/            # example: agent fixes a bug in hello_world.rb
    ├── README.md
    ├── main.py
    ├── hello_world.rb
    └── requirements.txt
```

## Environment

Uses the `cca-prep-venv` virtual environment at `~/venv/cca-prep-venv`.

```powershell
~\venv\cca-prep-venv\Scripts\Activate.ps1
```

See each subfolder's README for details.
# ClaudeCertifiedArchitect
