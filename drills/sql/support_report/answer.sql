SELECT
    teams.team_id,
    teams.name,
    COUNT(DISTINCT agents.agent_id) AS agents_count,
    COUNT(tickets.ticket_id) AS tickets_count,
    COUNT(DISTINCT tickets.client_id) AS clients_count,
    COUNT(tickets.ticket_id) - COUNT(minutes) AS unknown_minutes_count,
    SUM(
        CASE
            WHEN minutes <= 15 THEN 1
            ELSE 0
        END
    ) AS fast_count,
    COALESCE(SUM(minutes), 0) AS total_minutes,
    teams.target,
    CASE
        WHEN teams.target - SUM(
            CASE
                WHEN minutes <= 15 THEN 1
                ELSE 0
            END
        ) < 0 THEN 0
        ELSE teams.target - SUM(
            CASE
                WHEN minutes <= 15 THEN 1
                ELSE 0
            END
        )
    END AS remaining,
    CASE
        WHEN SUM(
            CASE
                WHEN minutes <= 15 THEN 1
                ELSE 0
            END
        ) >= teams.target THEN 1
        ELSE 0
    END AS plan_met
FROM teams
LEFT JOIN agents
    ON agents.team_id = teams.team_id
LEFT JOIN tickets
    ON tickets.agent_id = agents.agent_id
    AND tickets.day BETWEEN '2026-12-23' AND '2026-12-29'
    AND tickets.status = 'closed'
GROUP BY teams.team_id
ORDER BY fast_count DESC, tickets_count DESC, teams.team_id;
