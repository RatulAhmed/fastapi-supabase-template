from typing import List, Optional
from fastapi import APIRouter, HTTPException, status, Query, Depends
from app.models.schemas import BettingGame, BettingAnalysis
from app.services.betting import BettingService
from app.core.logging import get_logger
from app.core.security import get_current_user

logger = get_logger(__name__)
router = APIRouter()

# Initialize service
betting_service = BettingService()


@router.get("/games", response_model=List[BettingGame], tags=["betting"])
async def get_games(
    sport: Optional[str] = Query(None, description="Filter by sport"),
    league: Optional[str] = Query(None, description="Filter by league"),
    current_user: dict = Depends(get_current_user)
):
    """Get all betting games with optional filtering."""
    try:
        games = await betting_service.get_games(sport=sport, league=league)
        logger.info(f"User {current_user.get('id')} retrieved {len(games)} games")
        return games
    except Exception as e:
        logger.error(f"Error retrieving games: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve games"
        )


@router.get("/games/{game_id}", response_model=BettingGame, tags=["betting"])
async def get_game(
    game_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get a specific game by ID."""
    try:
        game = await betting_service.get_game_by_id(game_id)
        if not game:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Game with ID {game_id} not found"
            )
        logger.info(f"User {current_user.get('id')} retrieved game: {game_id}")
        return game
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving game {game_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve game"
        )


@router.get("/games/{game_id}/analysis", response_model=BettingAnalysis, tags=["betting"])
async def analyze_game(
    game_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Analyze a specific game and provide betting recommendations."""
    try:
        analysis = await betting_service.analyze_game(game_id)
        if not analysis:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Game with ID {game_id} not found"
            )
        logger.info(f"User {current_user.get('id')} analyzed game: {game_id}")
        return analysis
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing game {game_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to analyze game"
        )


@router.get("/games/trending", response_model=List[BettingGame], tags=["betting"])
async def get_trending_games(
    current_user: dict = Depends(get_current_user)
):
    """Get trending games based on betting activity."""
    try:
        trending_games = await betting_service.get_trending_games()
        logger.info(f"User {current_user.get('id')} retrieved {len(trending_games)} trending games")
        return trending_games
    except Exception as e:
        logger.error(f"Error retrieving trending games: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve trending games"
        )
