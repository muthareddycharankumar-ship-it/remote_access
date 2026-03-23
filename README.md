# Remote Access RDM System

A Docker-based remote access management system with backend services, database initialization, and SSH configuration.

## Project Structure

```
.
├── backend/              # Backend Python application
│   ├── main.py          # Main backend application
│   └── Dockerfile       # Docker configuration for backend
├── db/                   # Database configuration
│   └── init.sql         # Database initialization script
├── agent/               # Agent setup
│   └── install-agent.sh # Agent installation script
├── ssh/                 # SSH configuration
│   └── sshd_config      # SSH daemon configuration
├── docker-compose.yml   # Docker Compose orchestration
└── README.md            # This file
```

## Prerequisites

- Docker
- Docker Compose
- Python 3.x (for local development)
- PostgreSQL client (optional)

## Getting Started

### Using Docker Compose

1. Clone the repository:
   ```bash
   git clone https://github.com/muthareddycharankumar-ship-it/remote_access.git
   cd remote_access
   ```

2. Start the services:
   ```bash
   docker-compose up -d
   ```

3. Access the application as configured in docker-compose.yml

### Local Development

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the backend:
   ```bash
   python backend/main.py
   ```

## Components

### Backend
- Flask/FastAPI-based Python application
- Handles API requests and remote access management
- See `backend/main.py` for implementation details

### Database
- PostgreSQL database
- Initialized with `db/init.sql`
- Contains schema and initial data setup

### SSH
- Custom SSH daemon configuration
- Configured via `ssh/sshd_config`

### Agent
- Installation script in `agent/install-agent.sh`
- Sets up required agent components

## Configuration

Edit `docker-compose.yml` to modify:
- Port mappings
- Environment variables
- Volume mounts
- Service dependencies

## Database Setup

The database is automatically initialized when using Docker Compose. For manual setup, run:
```bash
psql -f db/init.sql
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Push to the branch
5. Open a Pull Request

## License

MIT License

## Support

For issues and questions, please open an issue on the GitHub repository.
