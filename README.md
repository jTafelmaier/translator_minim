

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
x | Not
x | Add 2
x | If c f1 f2
x | Function
x | Method
x | AtIndex 0
x | Slice 1
x | OverwriteAt 0 42
x | DeleteAt 0
x | Map Square
x | Filter [GreaterThan 10]
x | ToTuple2 f1 f2
```

</td>
<td>
    
```python
not x
x + 2
f1(x) if c(x) else f2(x)
Function(x)
x.Method()
x[0]
x[1:]
x[0] = 42
del x[0]
[xi**2 for xi in x]
[xi for xi in x if xi > 10]
(f1(x), f2(x))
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

