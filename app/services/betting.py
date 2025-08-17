from typing import List, Optional
from datetime import datetime, timedelta
import random

from app.core.logging import LoggerMixin
from app.models.schemas import BettingGame, BettingAnalysis


class BettingService(LoggerMixin):
    """Service for betting analysis and game management."""
    
    def __init__(self):
        self.logger.info("Initializing BettingService")
        # Mock data for development - replace with database in production
        self._mock_games = self._generate_mock_games()
    
    def _generate_mock_games(self) -> List[BettingGame]:
        """Generate mock betting games for development."""
        teams = [
            ("Lakers", "Warriors"), ("Celtics", "Heat"), ("Bulls", "Knicks"),
            ("Cowboys", "Eagles"), ("Patriots", "Bills"), ("Chiefs", "Raiders"),
            ("Yankees", "Red Sox"), ("Dodgers", "Giants"), ("Cubs", "Cardinals")
        ]
        
        games = []
        for i, (team1, team2) in enumerate(teams):
            game = BettingGame(
                id=f"game_{i+1}",
                home_team=team1,
                away_team=team2,
                spread=round(random.uniform(-10, 10), 1),
                home_odds=random.randint(-200, 200),
                away_odds=random.randint(-200, 200),
                game_date=datetime.utcnow() + timedelta(days=random.randint(1, 7)),
                sport=random.choice(["Basketball", "Football", "Baseball"]),
                league=random.choice(["NBA", "NFL", "MLB"])
            )
            games.append(game)
        
        return games
    
    async def get_games(self, sport: Optional[str] = None, league: Optional[str] = None) -> List[BettingGame]:
        """Get betting games with optional filtering."""
        self.logger.info(f"Fetching games - sport: {sport}, league: {league}")
        
        games = self._mock_games
        
        if sport:
            games = [game for game in games if game.sport.lower() == sport.lower()]
        
        if league:
            games = [game for game in games if game.league.lower() == league.lower()]
        
        return games
    
    async def get_game_by_id(self, game_id: str) -> Optional[BettingGame]:
        """Get a specific game by ID."""
        self.logger.info(f"Fetching game with ID: {game_id}")
        
        for game in self._mock_games:
            if game.id == game_id:
                return game
        
        return None
    
    async def analyze_game(self, game_id: str) -> Optional[BettingAnalysis]:
        """Analyze a betting game and provide recommendations."""
        self.logger.info(f"Analyzing game with ID: {game_id}")
        
        game = await self.get_game_by_id(game_id)
        if not game:
            return None
        
        # Mock analysis logic - replace with real analytics in production
        confidence = random.uniform(0.3, 0.9)
        recommended_pick = game.home_team if random.choice([True, False]) else game.away_team
        
        risk_levels = ["low", "medium", "high"]
        risk_level = random.choice(risk_levels)
        
        reasoning = f"Analysis based on {game.sport} statistics, team performance, and historical data."
        
        analysis = BettingAnalysis(
            game_id=game_id,
            recommended_pick=recommended_pick,
            confidence=round(confidence, 2),
            reasoning=reasoning,
            risk_level=risk_level
        )
        
        self.logger.info(f"Analysis complete for game {game_id}: {recommended_pick} (confidence: {confidence})")
        return analysis
    
    async def get_trending_games(self) -> List[BettingGame]:
        """Get trending games based on betting activity."""
        self.logger.info("Fetching trending games")
        
        # Mock trending logic - replace with real trending algorithm in production
        trending_games = random.sample(self._mock_games, min(5, len(self._mock_games)))
        return trending_games
