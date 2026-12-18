#!/bin/sh
# Download CREA's Russia Fossil Tracker daily export revenue estimates into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
api="https://api.russiafossiltracker.com/v0/counter?format=csv&date_from=2022-01-01"
curl -fsSL -A "$ua" "$api&aggregate_by=commodity_group,date" -o archive/counter-by-commodity-date.csv
curl -fsSL -A "$ua" "$api&aggregate_by=destination_region,date" -o archive/counter-by-destination-region-date.csv
