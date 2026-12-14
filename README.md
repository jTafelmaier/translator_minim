

## MINIM


#### A programming language with:
- minimal and unified syntax, few brackets and other special characters.
- safety features
- static typing
- potential of extensive automatic parallelization

```python
PYTHON                                MINIM equivalent
-----------------------------------------------------------------------
not var                               var | Not
var + 2                               var | Add 2
f1(var) if c(var) else f2(var)        var | If c f1 f2
Function(var)                         var | Function
var.Method()                          var | Method
var[0]                                var | AtIndex 0
var[1:]                               var | Slice 1
var[0] = 42                           var | OverwriteAt 0 42
del var[0]                            var | DeleteAt 0
[x**2 for x in var]                   var | Map Square
[x for x in var if x > 10]            var | Filter [GreaterThan 10]
```

#### Program example:
```python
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
```

