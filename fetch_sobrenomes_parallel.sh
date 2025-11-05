#!/bin/bash
# Fetch all pages from IBGE surnames API in parallel and save to a single JSON file

BASE_URL="https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/sobrenome"
OUTPUT_FILE="sobrenomes_completo.json"
TEMP_DIR="./temp_sobrenomes"
PARALLEL_JOBS=20

echo "Fetching first page to determine total pages..."
first_page=$(curl -s "${BASE_URL}?page=1")
total_pages=$(echo "$first_page" | jq -r '.totalPages')
total_count=$(echo "$first_page" | jq -r '.count')

echo "Total pages: $total_pages"
echo "Total items expected: $total_count"

# Create temp directory
mkdir -p "$TEMP_DIR"

# Function to fetch a single page
fetch_page() {
    local page=$1
    local url="${BASE_URL}?page=${page}"
    local output="${TEMP_DIR}/page_$(printf "%05d" $page).json"

    curl -s "$url" | jq -c '.items[]' > "$output"
}

export -f fetch_page
export BASE_URL TEMP_DIR

# Fetch all pages in parallel
echo "Fetching all pages (parallel jobs: $PARALLEL_JOBS)..."
seq 1 $total_pages | xargs -P $PARALLEL_JOBS -I {} bash -c 'fetch_page {}'

# Combine all pages into single JSON file
echo "Combining all pages into single file..."
echo "[" > "$OUTPUT_FILE"

first=true
for ((page=1; page<=$total_pages; page++)); do
    file="${TEMP_DIR}/page_$(printf "%05d" $page).json"

    if [ -f "$file" ] && [ -s "$file" ]; then
        if [ "$first" = true ]; then
            first=false
        else
            echo "," >> "$OUTPUT_FILE"
        fi
        cat "$file" | sed '$!s/$/,/' >> "$OUTPUT_FILE"
    fi

    # Progress indicator
    if [ $((page % 100)) -eq 0 ]; then
        echo -ne "Processing page $page/$total_pages...\r"
    fi
done

echo "" >> "$OUTPUT_FILE"
echo "]" >> "$OUTPUT_FILE"

# Clean up temp directory
rm -rf "$TEMP_DIR"

echo -e "\nFetched all pages successfully!"
echo "Saved to $OUTPUT_FILE"

# Count total items in output file
item_count=$(jq '. | length' "$OUTPUT_FILE")
echo "Total items saved: $item_count"
