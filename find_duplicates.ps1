$json = Get-Content 'data/layouts/layouts.json' -Raw | ConvertFrom-Json
$idMap = @{}

foreach ($layout in $json.layouts) {
    $id = $layout.id
    if (-not $idMap.ContainsKey($id)) {
        $idMap[$id] = @()
    }
    $idMap[$id] += @{
        index = $json.layouts.IndexOf($layout)
        hasVersion = $layout | Get-Member -Name layout_version -ErrorAction SilentlyContinue
        version = $layout.layout_version
    }
}

$duplicates = $idMap.GetEnumerator() | Where-Object { $_.Value.Count -gt 1 }

if ($duplicates) {
    foreach ($dup in $duplicates | Sort-Object Name) {
        Write-Host "Duplicate: $($dup.Name) ($($dup.Value.Count) times)"
        for ($i = 0; $i -lt $dup.Value.Count; $i++) {
            $item = $dup.Value[$i]
            Write-Host "  [$i] layout_version: $($item.version)"
        }
    }
} else {
    Write-Host "No duplicates found"
}
