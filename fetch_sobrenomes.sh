#!/bin/bash
# Fetch all pages from IBGE surnames API and save to a single JSON file

BASE_URL="https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/sobrenome"
OUTPUT_FILE="sobrenomes_completo.json"

echo "Fetching first page to determine total pages..."
first_page=$(curl -s "${BASE_URL}?page=1")
total_pages=$(echo "$first_page" | jq -r '.totalPages')
total_count=$(echo "$first_page" | jq -r '.count')

echo "Total pages: $total_pages"
echo "Total items expected: $total_count"

# Start JSON array
echo "[" > "$OUTPUT_FILE"

# Fetch all pages
for ((page=1; page<=$total_pages; page++)); do
    echo -ne "Fetching page $page/$total_pages...\r"

    # Fetch page data
    page_data=$(curl -s "${BASE_URL}?page=${page}")

    # Extract items and append to file
    items=$(echo "$page_data" | jq -c '.items[]')

    # Add comma separator except for first page
    if [ $page -gt 1 ]; then
        echo "," >> "$OUTPUT_FILE"
    fi

    # Append items (without trailing comma on last item of each page)
    echo "$items" | sed '$!s/$/,/' >> "$OUTPUT_FILE"
done

# Close JSON array
echo "" >> "$OUTPUT_FILE"
echo "]" >> "$OUTPUT_FILE"

echo -e "\nFetched all pages successfully!"
echo "Saved to $OUTPUT_FILE"

# Count total items in output file
item_count=$(jq '. | length' "$OUTPUT_FILE")
echo "Total items saved: $item_count"
