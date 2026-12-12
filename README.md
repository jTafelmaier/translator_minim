

## ONE

#### A programming language with:
- unified syntax
- simplicity / intuitive readability
- safety features
- capability of extensive automatic parallelization

#### Unified syntax:
```
OPERATION                           PYTHON                              ONE
----------------------------------------------------------------------------------------------------
operator - unary                    not X                               X | Not
operator - binary                   X + 2                               X | Add 2
operator - ternary                  f1(X) if c(X) else f2(X)            X | If c f1 f2
calls - function                    Function(X)                         X | Function
calls - method                      X.Method()                          X | Method
indexing - access                   X[0]                                X | AtIndex 0
indexing - slicing                  X[1:]                               X | Slice 1
indexing - overwrite                X[0] = 42                           X | OverwriteAt 0 42
indexing - delete                   del X[0]                            X | DeleteAt 0
list comprehension - map            [x**2 for x in X]                   X | Map Square
list comprehension - filter         [x for x in X if x > 10]            X | Filter (GreaterThan 10)
```

#### Example:
```
START ANY Main
    | To "Test, Hello, World, "
    | Split ", "
    | Filter IsNotEmpty
    | Map Length
    | GetAverage
    | WriteToConsole

    START TEXT IsNotEmpty
        | Length
        | GreaterThan 0

START LIST[INTEGER] GetAverage
    | Length
    + countItems
    | To input
    | Sum
    | DivideFloat countItems
```

