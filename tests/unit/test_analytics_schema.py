import json

from app.schemas.analytics import (
    AnalyticsDashboardResponse,
    JournalAnalyticsResponse,
    ProductivityMetricsResponse,
    WritingPatternsResponse,
    WritingStreakBase,
)


def test_writing_streak_omits_empty_dates_when_serialized():
    streak = WritingStreakBase(
        current_streak=0,
        longest_streak=0,
        total_entries=0,
        total_words=0,
        average_words_per_entry=0.0,
    )

    payload = streak.model_dump()
    assert payload["current_streak"] == 0
    assert payload["longest_streak"] == 0
    assert "last_entry_date" not in payload
    assert "streak_start_date" not in payload

    json_payload = json.loads(streak.model_dump_json())
    assert "last_entry_date" not in json_payload
    assert "streak_start_date" not in json_payload


def test_dashboard_nested_writing_streak_omits_empty_dates_when_serialized():
    dashboard = AnalyticsDashboardResponse(
        writing_streak=WritingStreakBase(
            current_streak=0,
            longest_streak=0,
            total_entries=0,
            total_words=0,
            average_words_per_entry=0.0,
        ),
        writing_patterns=WritingPatternsResponse(
            period_days=30,
            entries_by_day=[],
            mood_patterns=[],
            top_tags=[],
        ),
        productivity=ProductivityMetricsResponse(
            current_month_entries=0,
            current_month_words=0,
            entry_growth_percentage=0.0,
            average_daily_entries=0.0,
            average_words_per_day=0.0,
        ),
        journals=JournalAnalyticsResponse(journals=[]),
        summary={
            "total_journals": 0,
            "total_entries": 0,
            "current_streak": 0,
            "longest_streak": 0,
        },
    )

    payload = dashboard.model_dump()
    assert payload["writing_streak"]["current_streak"] == 0
    assert "last_entry_date" not in payload["writing_streak"]
    assert "streak_start_date" not in payload["writing_streak"]

    json_payload = json.loads(dashboard.model_dump_json())
    assert "last_entry_date" not in json_payload["writing_streak"]
    assert "streak_start_date" not in json_payload["writing_streak"]
