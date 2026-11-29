# Flowchart Collection

The following Mermaid flowcharts can be viewed in GitHub Markdown. Open this file on GitHub to see the diagrams rendered.

## 1. Student Registration
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number, name, marks, attendance/]
 B --> C{Input valid?}
 C -- No --> D[Display validation error]
 D --> B
 C -- Yes --> E{Roll number exists?}
 E -- Yes --> F[Display duplicate error]
 E -- No --> G[Add student to list]
 G --> H[Save JSON file]
 H --> I([End])
```

## 2. Student Search
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Search student list]
 C --> D{Record found?}
 D -- Yes --> E[Display student details]
 D -- No --> F[Display not found]
 E --> G([End])
 F --> G
```

## 3. Update Record
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Find student]
 C --> D{Found?}
 D -- No --> E[Display not found]
 D -- Yes --> F[/Enter updated details/]
 F --> G{Updated values valid?}
 G -- No --> H[Display error]
 H --> F
 G -- Yes --> I[Update record and save]
 E --> J([End])
 I --> J
```

## 4. Delete Record
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Find student]
 C --> D{Found?}
 D -- Yes --> E[Remove student]
 E --> F[Save JSON file]
 D -- No --> G[Display not found]
 F --> H([End])
 G --> H
```

## 5. Save Data
```mermaid
flowchart TD
 A([Start]) --> B[Open JSON file in write mode]
 B --> C[Serialize student list]
 C --> D[Write data]
 D --> E[Close file]
 E --> F([End])
```

## 6. Load Data
```mermaid
flowchart TD
 A([Start]) --> B[Open JSON file]
 B --> C{File exists?}
 C -- No --> D[Return empty student list]
 C -- Yes --> E[Read and decode JSON]
 E --> F{Valid JSON?}
 F -- Yes --> G[Return student records]
 F -- No --> H[Display data error]
 D --> I([End])
 G --> I
 H --> I
```

## 7. Generate Report Card
```mermaid
flowchart TD
 A([Start]) --> B[/Enter roll number/]
 B --> C[Search student]
 C --> D{Found?}
 D -- No --> E[Display not found]
 D -- Yes --> F[Calculate average, max and min]
 F --> G[Calculate grade]
 G --> H[Display and save report]
 E --> I([End])
 H --> I
```
