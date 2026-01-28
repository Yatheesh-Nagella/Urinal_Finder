# Urinal Finder Algorithm
## Problem Statement

Given a string representing a row of urinals where 'x' (or 'X') represents an occupied urinal and '_' represents an empty one, find the best urinal position that maximizes distance from all occupied urinals.

## Algorithm Approach

1. Parse Input: Identify all occupied and empty positions
2. Handle Edge Cases: Check for all occupied or all empty scenarios
3. Calculate Distances: For each empty urinal, compute the minimum distance to any occupied urinal
4. Maximize Distance: Select the empty urinal with the maximum minimum distance