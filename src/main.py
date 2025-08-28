"""Vector similarity search using famous landmarks worldwide."""

import numpy as np
import faiss
import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import List, Tuple, Dict, Any

app = typer.Typer(help="Find nearest landmarks using vector similarity search")
console = Console()

# Famous landmarks from around the world with their coordinates
LANDMARKS = [
    {
        "id": "01",
        "name": "Eiffel Tower",
        "city": "Paris, France",
        "coordinates": [48.8584, 2.2945],
    },
    {
        "id": "02", 
        "name": "Statue of Liberty",
        "city": "New York, USA",
        "coordinates": [40.6892, -74.0445],
    },
    {
        "id": "03",
        "name": "Big Ben",
        "city": "London, UK", 
        "coordinates": [51.5007, -0.1246],
    },
    {
        "id": "04",
        "name": "Sydney Opera House",
        "city": "Sydney, Australia",
        "coordinates": [-33.8568, 151.2153],
    },
    {
        "id": "05",
        "name": "Christ the Redeemer",
        "city": "Rio de Janeiro, Brazil",
        "coordinates": [-22.9519, -43.2105],
    },
    {
        "id": "06",
        "name": "Colosseum",
        "city": "Rome, Italy",
        "coordinates": [41.8902, 12.4922],
    },
    {
        "id": "07",
        "name": "Taj Mahal", 
        "city": "Agra, India",
        "coordinates": [27.1751, 78.0421],
    },
    {
        "id": "08",
        "name": "Machu Picchu",
        "city": "Cusco, Peru", 
        "coordinates": [-13.1631, -72.5450],
    },
    {
        "id": "09",
        "name": "Great Wall of China",
        "city": "Beijing, China",
        "coordinates": [40.4319, 116.5704],
    },
    {
        "id": "10",
        "name": "Burj Khalifa",
        "city": "Dubai, UAE",
        "coordinates": [25.1972, 55.2744],
    },
    {
        "id": "11",
        "name": "Golden Gate Bridge",
        "city": "San Francisco, USA",
        "coordinates": [37.8199, -122.4783],
    },
    {
        "id": "12",
        "name": "Tower Bridge",
        "city": "London, UK",
        "coordinates": [51.5055, -0.0754],
    },
    {
        "id": "13",
        "name": "CN Tower",
        "city": "Toronto, Canada", 
        "coordinates": [43.6426, -79.3871],
    },
    {
        "id": "14",
        "name": "Mount Fuji",
        "city": "Honshu, Japan",
        "coordinates": [35.3606, 138.7274],
    },
    {
        "id": "15",
        "name": "Sagrada Familia",
        "city": "Barcelona, Spain",
        "coordinates": [41.4036, 2.1744],
    },
]


class LandmarkSearch:
    """Vector similarity search engine for landmarks."""
    
    def __init__(self):
        self.landmarks = LANDMARKS
        self.index = None
        self.vectors = None
        self._build_index()
    
    def _build_index(self):
        """Build FAISS index from landmark coordinates."""
        # Convert coordinates to numpy array
        self.vectors = np.array(
            [landmark["coordinates"] for landmark in self.landmarks]
        ).astype("float32")
        
        # Create FAISS index using L2 (Euclidean) distance
        self.index = faiss.IndexFlatL2(2)  # 2 dimensions (lat, lon)
        self.index.add(self.vectors)
        
        console.print(f"✅ Index built with {self.index.ntotal} landmarks", style="green")
    
    def search(
        self, 
        query_coords: List[float], 
        k: int = 5
    ) -> List[Tuple[Dict[str, Any], float]]:
        """Search for k nearest landmarks to query coordinates."""
        # Prepare query vector
        query_vector = np.array([query_coords]).astype("float32")
        
        # Perform search
        distances, indices = self.index.search(query_vector, k)
        
        # Return results with landmark info and distances
        results = []
        for i, idx in enumerate(indices[0]):
            landmark = self.landmarks[idx]
            distance = distances[0][i]
            results.append((landmark, distance))
        
        return results


def format_results_table(results: List[Tuple[Dict[str, Any], float]]) -> Table:
    """Create a rich table displaying search results."""
    table = Table(title="🌍 Nearest Landmarks", show_header=True)
    table.add_column("Rank", style="bold blue", width=6)
    table.add_column("Landmark", style="bold", min_width=20)
    table.add_column("Location", style="dim", min_width=20)
    table.add_column("Distance", style="magenta", justify="right")
    
    for i, (landmark, distance) in enumerate(results, 1):
        table.add_row(
            str(i),
            landmark["name"],
            landmark["city"],
            f"{distance:.6f}"
        )
    
    return table


@app.command()
def search(
    latitude: float = typer.Argument(..., help="Latitude coordinate"),
    longitude: float = typer.Argument(..., help="Longitude coordinate"), 
    count: int = typer.Option(5, "--count", "-c", help="Number of nearest landmarks to find")
):
    """Find nearest landmarks to given coordinates."""
    
    # Validate inputs
    if not (-90 <= latitude <= 90):
        console.print("❌ Latitude must be between -90 and 90", style="red")
        raise typer.Exit(1)
    
    if not (-180 <= longitude <= 180):
        console.print("❌ Longitude must be between -180 and 180", style="red")
        raise typer.Exit(1)
        
    if count < 1 or count > len(LANDMARKS):
        console.print(f"❌ Count must be between 1 and {len(LANDMARKS)}", style="red")
        raise typer.Exit(1)
    
    # Initialize search engine
    with console.status("[bold green]Building search index..."):
        search_engine = LandmarkSearch()
    
    # Perform search
    console.print(f"\n🔍 Searching for {count} nearest landmarks to coordinates: {latitude}, {longitude}")
    
    results = search_engine.search([latitude, longitude], count)
    
    # Display results
    console.print()
    table = format_results_table(results)
    console.print(table)
    
    # Additional info
    console.print(f"\n💡 Distances are calculated using Euclidean distance in coordinate space")


@app.command()
def list_landmarks():
    """List all available landmarks in the database."""
    table = Table(title="🏛️ All Landmarks in Database", show_header=True)
    table.add_column("ID", style="dim", width=4)
    table.add_column("Landmark", style="bold", min_width=25)
    table.add_column("Location", style="dim", min_width=20)
    table.add_column("Coordinates", style="magenta", justify="right")
    
    for landmark in LANDMARKS:
        lat, lon = landmark["coordinates"]
        table.add_row(
            landmark["id"],
            landmark["name"],
            landmark["city"],
            f"{lat:.4f}, {lon:.4f}"
        )
    
    console.print(table)


@app.command()
def demo():
    """Run a demo search from the Statue of Liberty coordinates."""
    console.print(Panel.fit(
        "🗽 Demo: Finding landmarks near the Statue of Liberty\n"
        "Coordinates: 40.6892, -74.0445 (New York, USA)",
        title="Demo Mode"
    ))
    
    # Use Statue of Liberty coordinates but search for 6 to see other results
    search_engine = LandmarkSearch()
    results = search_engine.search([40.6892, -74.0445], 6)
    
    console.print()
    table = format_results_table(results)
    console.print(table)
    
    console.print("\n💡 Try your own coordinates with: proxima search <latitude> <longitude>")


if __name__ == "__main__":
    app()