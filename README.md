# Proxima - Vector Similarity Search for Landmarks

A demonstration of vector similarity search using FAISS to find the nearest famous landmarks to any given coordinates on Earth.

## Features

- 🌍 Search for landmarks near any latitude/longitude coordinates
- 📊 Beautiful CLI interface with rich tables and colors
- 🗺️ Dataset of 15 famous landmarks worldwide
- ⚡ Fast vector similarity search using FAISS
- 🎯 Euclidean distance calculations in coordinate space

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for dependency management:

```bash
# Clone and navigate to project
cd proxima

# Install dependencies and run
uv run python -m src.main --help
```

## Usage

### Demo Mode
Run a demo search from the Statue of Liberty:
```bash
uv run python -m src.main demo
```

### Search for Landmarks
Find landmarks near specific coordinates:
```bash
uv run python -m src.main search 48.8584 2.2945 --count 5
# Finds 5 landmarks nearest to the Eiffel Tower
```

### List All Landmarks
View all landmarks in the database:
```bash
uv run python -m src.main list-landmarks
```

## How It Works

1. **Vector Representation**: Each landmark is represented as a 2D vector using its latitude and longitude coordinates
2. **FAISS Index**: The vectors are stored in a FAISS IndexFlatL2 for efficient similarity search
3. **Euclidean Distance**: Similarity is calculated using L2 (Euclidean) distance between coordinate vectors
4. **Nearest Neighbors**: Returns the k nearest landmarks ranked by distance

## Landmarks Dataset

The project includes 15 famous landmarks:
- Eiffel Tower (Paris)
- Statue of Liberty (New York)
- Big Ben (London)
- Sydney Opera House (Australia)
- Christ the Redeemer (Brazil)
- And 10 more...

## Technical Details

- **Language**: Python 3.11+
- **Vector Database**: FAISS (Facebook AI Similarity Search)
- **CLI Framework**: Typer with Rich for beautiful output
- **Distance Metric**: L2 (Euclidean) distance
- **Dimensions**: 2D vectors (latitude, longitude)

## Example Output

```text
🔍 Searching for 5 nearest landmarks to coordinates: 40.6892, -74.0445

                          🌍 Nearest Landmarks
┏━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┓
┃ Rank   ┃ Landmark             ┃ Location               ┃    Distance ┃
┡━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━┩
│ 1      │ Statue of Liberty    │ New York, USA          │    0.000000 │
│ 2      │ CN Tower             │ Toronto, Canada        │   37.265923 │
│ 3      │ Golden Gate Bridge   │ San Francisco, USA     │ 2354.065918 │
└────────┴──────────────────────┴────────────────────────┴─────────────┘
```

## Portfolio Showcase

This project demonstrates:
- Vector similarity search implementation
- FAISS vector database usage
- CLI application development with Typer
- Modern Python packaging with uv
- Clean code architecture and documentation
