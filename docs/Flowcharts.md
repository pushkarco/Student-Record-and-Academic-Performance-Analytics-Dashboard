# Flowchart Design

## Importing Datasets
```mermaid
flowchart TD
 A([Start]) --> B[/Select CSV dataset/]
 B --> C[Read CSV with Pandas]
 C --> D{Required columns present?}
 D -- No --> E[Show schema error]
 D -- Yes --> F[Return imported DataFrame]
 E --> G([Stop])
 F --> G
```

## Data Cleaning
```mermaid
flowchart TD
 A([Start]) --> B[Inspect rows, types and missing values]
 B --> C[Remove exact duplicates]
 C --> D[Convert numeric fields]
 D --> E[Mark invalid values as missing]
 E --> F[Impute or recalculate missing values]
 F --> G[Remove rows missing key identity fields]
 G --> H[Recalculate grades]
 H --> I[Save cleaned CSV]
 I --> J([Stop])
```

## Marks Calculation
```mermaid
flowchart TD
 A([Start]) --> B[Read cleaned marks]
 B --> C[Group marks by student and semester]
 C --> D[Calculate average marks]
 D --> E[Sort averages]
 E --> F[Return class average and toppers]
 F --> G([Stop])
```

## Grade Assignment
```mermaid
flowchart TD
 A([Start]) --> B[/Read mark from 0 to 100/]
 B --> C{Mark >= 90?}
 C -- Yes --> D[Grade A+]
 C -- No --> E{Mark >= 80?}
 E -- Yes --> F[Grade A]
 E -- No --> G{Mark >= 70?}
 G -- Yes --> H[Grade B]
 G -- No --> I{Mark >= 60?}
 I -- Yes --> J[Grade C]
 I -- No --> K{Mark >= 50?}
 K -- Yes --> L[Grade D]
 K -- No --> M[Grade F]
 D --> N([Return Grade])
 F --> N
 H --> N
 J --> N
 L --> N
 M --> N
```

## Performance Analysis
```mermaid
flowchart TD
 A([Start]) --> B[Load cleaned DataFrame]
 B --> C[Calculate student and subject statistics]
 C --> D[Analyze grades and attendance]
 D --> E[Compare semester averages]
 E --> F[Identify top performers and support candidates]
 F --> G[Prepare academic insights]
 G --> H([Stop])
```

## Dashboard Generation
```mermaid
flowchart TD
 A([Start]) --> B[Load cleaned dataset]
 B --> C[/Apply course, semester and subject filters/]
 C --> D[Calculate KPIs and insights]
 D --> E[Generate charts]
 E --> F[Display tables and summary]
 F --> G[Enable CSV and text exports]
 G --> H([Stop])
```
