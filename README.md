

## MINIM


#### A programming language with:
- minimal, unified syntax. few brackets and other special characters
- safety features, static typing
- potential of extensive automatic parallelization

![Missing image](documentation/screenshots/python_equivalences.png "Python equivalences")

#### Program example:
```
WHERE ANY Main
    | To "$20, $40, $10, $40, "
    | Replace "$" ""
    | Split ", "
    | Filter IsNotEmpty
    | Map ToInteger
    | GetStatistics
    | .average
    | ToText
    | WriteToConsoleAs [Wrap "Average price: " "$"]

    WHERE TEXT IsNotEmpty
        | Length
        | GreaterThan 0


DATA STATISTICS
    - INTEGER count
    - INTEGER average


WHERE LIST[INTEGER] GetStatistics
    | STATISTICS Length GetAverage

    WHERE LIST[INTEGER] GetAverage
        | Length
        + countItems
        | To input
        | Sum
        | DivideFloat countItems

```

