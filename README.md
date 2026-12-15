

## MINIM

#### A programming language with:
- unified syntax style for all types of functions; execution order is reading order
- few brackets and other special characters
- safety features to minimize unintended state interactions
- static typing
- potential of extensive automatic parallelization

<table>
<tr>
<td>MINIM expression</td>
<td>Python equivalent</td>
</tr>
<tr>
<td>

```bash
var | Not
var | Add 2
var | If c f1 f2
var | Function
var | Method
var | AtIndex 0
var | Slice 1
var | OverwriteAt 0 42
var | DeleteAt 0
var | Map Square
var | Filter [GreaterThan 10]
var | ToTuple2 f1 f2
```

</td>
<td>
    
```python
not var
var + 2
f1(var) if c(var) else f2(var)
Function(var)
var.Method()
var[0]
var[1:]
var[0] = 42
del var[0]
[x**2 for x in var]
[x for x in var if x > 10]
(f1(var), f2(var))
```

</td>
</tr>
</table>

#### Program example:
```bash
WHERE ANY Main
    | To "€20, €40, €10, €40, "
    | Replace "€" ""
    | Split ", "
    | Filter IsNotEmpty
    | Map ToInteger
    | GetStatistics
    | .average
    | ToText
    | WriteToConsoleAs [Wrap "Average price: " "€"]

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

