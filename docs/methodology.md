# Methodology

Three plants and five warehouses serve eight zones at default scale. Seeded integer draws set leg rates, plant supply, warehouse throughput and zonal demand. A complete route has both legs. There are no missing routes.

Combine inbound and outbound rates for each path. Repeated node capacities and demand apply once per node.

HiGHS solves a continuous linear program. Each path consumes equal units on both legs. Supply, warehouse capacity and zonal demand are upper bounds. Every unserved unit costs $60. Greedy takes the lowest-cost available path under identical limits.

Fill is shipped units divided by requested units. Freight is the sum of units times both leg rates. Objective equals freight plus shortage penalty.

Closing a busy warehouse can lower freight simply because fewer units ship. Read freight alongside fill and shortage penalties.

One-period demand is known. Fixed costs, truck sizes, inventory carryover and lead times are outside the model.
