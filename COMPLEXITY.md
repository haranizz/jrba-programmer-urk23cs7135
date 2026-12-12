
# Time and Space Complexity – Vaigai Parcel Service

This document explains the time and space complexity of the algorithms implemented in algorithms.py.

| Function | Time Complexity | Space Complexity | Reason |
|---|---|---|---|
| binary_search() | O(log n) | O(1) | The search range is divided into half during every iteration. Only a fixed number of variables are used. |
| merge_sort() | O(n log n) | O(n) | The list is divided into halves recursively and merged in sorted order. Temporary lists require additional memory. |
| find_duplicates() | O(n + d log d) | O(n) | A set checks duplicates in average O(n) time. Sorting the d duplicate IDs takes O(d log d) time. |
| top_k_heaviest() | O(n log n) | O(n) | The parcels are sorted by weight and ID. A new sorted list is created. |
| shortest_route() | O((V + E) log V) | O(V + E) | Dijkstra's algorithm uses a priority queue to process towns and their connecting roads. |

## Notation

- n = Number of input elements.
- d = Number of duplicate IDs.
- V = Number of towns (vertices).
- E = Number of roads (edges).

## Conclusion

Binary search provides efficient searching in a sorted list. Merge sort provides stable sorting. Sets help identify duplicate IDs efficiently. Dijkstra's algorithm with a priority queue finds the shortest route between towns.
