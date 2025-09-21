
import React, { useEffect, useState } from "react";
import "./styles.css";

function App() {
  const [games, setGames] = useState([]);
  const [parlays, setParlays] = useState([]);

  useEffect(() => {
    fetch("/api/games")
      .then(res => res.json())
      .then(setGames);
    fetch("/api/parlays")
      .then(res => res.json())
      .then(setParlays);
  }, []);

  return (
    <div className="App">
      <h1>🏈 SmartPicks: NFL Parlay Generator</h1>

      <section>
        <h2>🔥 Suggested Parlays</h2>
        {parlays.map((parlay, i) => (
          <div key={i} className="parlay-card">
            <h3>{parlay.type}</h3>
            <ul>
              {parlay.bets.map((bet, j) => (
                <li key={j}>{bet.team} - {bet.bet}</li>
              ))}
            </ul>
            <p>Odds: <strong>{parlay.odds}</strong></p>
          </div>
        ))}
      </section>

      <section>
        <h2>📅 Upcoming Games</h2>
        {games.length > 0 ? games.map((game, i) => (
          <div key={i} className="game-card">
            <h4>{game.home_team} vs {game.away_team}</h4>
            <p>{new Date(game.commence_time).toLocaleString()}</p>
          </div>
        )) : <p>Loading games...</p>}
      </section>
    </div>
  );
}

export default App;
