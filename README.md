Sea level is rising at 125 of 144 long-running US tide gauges, typically by about 3 millimetres a year, roughly a foot a century. On the mainland it is rising fastest on the Gulf coast, where the land itself is sinking: by 12 mm a year at Eagle Point on Galveston Bay, Texas, and 9 mm at Grand Isle, Louisiana. It is falling only where the land is rising: at 14 of 18 gauges in Alaska and five of the 13 from Crescent City, just south of the Oregon border, to the Canadian border, though not at Seattle. At three of those five (Port Orford, Astoria and Cherry Point) the fall is no bigger than the margin of error. The fall is fastest at Skagway, Alaska, at 18 mm a year. This dataset gives NOAA's relative sea level trend for every US tide gauge with a long enough record, with the period it covers, its uncertainty and any earthquake that shifted it.

## What stands out

- **New York and Boston see about 3 mm a year** (The Battery, since 1856, and Boston), Key West 2.6 mm and San Francisco 2 mm.
- **Earthquakes can change the trend overnight**: at Pago Pago, American Samoa, the land sank in the 2009 earthquake, and sea level has risen 15 mm a year since, against 2.5 mm before.
- **Half the gauges have records going back to 1960 or earlier**, the longest to 1856. Eagle Point's starts in 1993, Grand Isle's in 1947.

## Data

- `data/sea-level-trends.csv`: one row per tide gauge: station number and name, location, the months the trend covers, the trend in millimetres per year with NOAA's uncertainty, the earlier trend where an earthquake or a change of datum broke the record, and any events NOAA notes. NOAA's US list includes gauges in US territories, Bermuda and the Marshall Islands.

These are relative trends: they measure the sea against the land at each gauge, so they combine the rise of the ocean with the land sinking (as on the Gulf coast, from sediment compaction and the extraction of oil, gas and water) or rising (as in Alaska, where land rebounds after glaciers melt). NOAA fits a straight line to monthly means after removing the seasonal cycle; a straight line does not show whether the rise is speeding up. The trends cover different periods, from 16 years to 170, so compare them with care.

## Source and licence

NOAA Center for Operational Oceanographic Products and Services, [Relative Sea Level Trends](https://tidesandcurrents.noaa.gov/sltrends/), from its sea level trends API. A work of the US federal government, in the public domain in the US; this package is also dedicated to the public domain. Please credit NOAA Tides and Currents.

## Upkeep

Updated annually. A GitHub Actions job reads the trends each month, rebuilds the file with `python3 scripts/build.py` (which retries when the service returns an incomplete list), runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. NOAA recomputes the trends once a year.
