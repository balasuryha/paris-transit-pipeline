-- 1. Confirm the full stop-times table row count
SELECT COUNT(*) AS row_count
FROM paris_transit.stop_times_full;


-- 2. Top stops by scheduled stop-time records
SELECT
  s.stop_name,
  t.stop_id,
  COUNT(*) AS scheduled_stop_events
FROM paris_transit.stop_times_full AS t
JOIN paris_transit.stops AS s
  ON t.stop_id = s.stop_id
GROUP BY s.stop_name, t.stop_id
ORDER BY scheduled_stop_events DESC
LIMIT 10;


-- 3. Routes with the most trips listed in the feed
SELECT
  r.route_short_name,
  r.route_long_name,
  COUNT(*) AS trips_in_feed
FROM paris_transit.trips AS t
JOIN paris_transit.routes AS r
  ON t.route_id = r.route_id
GROUP BY r.route_short_name, r.route_long_name
ORDER BY trips_in_feed DESC
LIMIT 10;


-- 4. Trips scheduled for a chosen date.
-- This example uses 2026-12-17, a Thursday.
WITH active_services AS (
  SELECT service_id
  FROM paris_transit.calendar
  WHERE start_date <= '20261217'
    AND end_date >= '20261217'
    AND thursday = 1

  UNION

  SELECT service_id
  FROM paris_transit.calendar_dates
  WHERE date = '20261217'
    AND exception_type = 1
),
removed_services AS (
  SELECT service_id
  FROM paris_transit.calendar_dates
  WHERE date = '20261217'
    AND exception_type = 2
)
SELECT COUNT(*) AS scheduled_trips
FROM paris_transit.trips AS t
JOIN active_services AS a
  ON t.service_id = a.service_id
LEFT JOIN removed_services AS r
  ON t.service_id = r.service_id
WHERE r.service_id IS NULL;