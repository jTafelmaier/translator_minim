

## MINIM


#### A programming language with:
- minimal, unified syntax. few brackets and other special characters
- safety features, static typing
- potential of extensive automatic parallelization


```
  PYTHON                              minim equivalent
-----------------------------------------------------------------------
  not X                               X | Not
  X + 2                               X | Add 2
  f1(X) if c(X) else f2(X)            X | If c f1 f2
  Function(X)                         X | Function
  X.Method()                          X | Method
  X[0]                                X | AtIndex 0
  X[1:]                               X | Slice 1
  X[0] = 42                           X | OverwriteAt 0 42
  del X[0]                            X | DeleteAt 0
  [x**2 for x in X]                   X | Map Square
  [x for x in X if x > 10]            X | Filter [GreaterThan 10]
```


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

