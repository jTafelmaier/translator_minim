

## MINIM

#### A programming language with:
- unified syntax across every type of function; execution order is reading order
- few brackets and other special characters
- static typing
- stateless sub-language
- potential of extensive automatic parallelization

<table>
<tr>
<td>Python expression</td>
<td>MINIM equivalent</td>
</tr>
<tr>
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
</tr>
</table>

#### Program example:
```bash
DATA PERSON_FINANCES
    - TEXT name
    - INTEGER savings
    - INTEGER debt


WHERE ANY Main
    | StartFrom "Amanda, 40000, 0; John, 20000, 1000; Pauline, 10000, 8000; Rico, 40000, 2000"
    | Split "; "
    | Map GetDataFinances
    + list_finances
    | Map Savings
    | GetAverage
    | ToText
    | WriteToConsoleAs [Wrap "Average savings: " "€"]
    | StartFrom list_finances
    | Map Debt
    | GetAverage
    | ToText
    | WriteToConsoleAs [Wrap "Average debt: " "€"]

    WHERE TEXT GetDataFinances
        | Split ", "
        | Person_Finances [AtIndex 0] GetSavings GetDebt

        WHERE LIST GetSavings
            | AtIndex 1
            | ToInteger

        WHERE LIST GetDebt
            | AtIndex 2
            | ToInteger

    WHERE LIST GetAverage
        | Sum
        | DivideFloat [input | Length]
```

