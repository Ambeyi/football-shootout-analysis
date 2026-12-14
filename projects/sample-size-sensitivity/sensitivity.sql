SELECT strength, COUNT(*) AS teams,
       SUM(appearances <= 5) AS small_teams,
       AVG(ABS(shift_pp)) AS mean_absolute_shift_pp,
       AVG(CASE WHEN appearances <= 5 THEN ABS(shift_pp) END) AS small_shift_pp,
       AVG(CASE WHEN appearances > 5 THEN ABS(shift_pp) END) AS larger_shift_pp
FROM estimates
GROUP BY strength ORDER BY strength;
