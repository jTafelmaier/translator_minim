

## MINIM

#### A programming language with:
- unified syntax across every type of function; execution order is reading order
- few brackets and other special characters
- static typing
- stateless sub-language
- potential of extensive automatic parallelization

<table>
<tr>
<td>Python statement</td>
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
var = x
```

</td>
<td>

```csharp
x | Not
x | Add 2
x | If c f1 f2
x | Function
x | Method
x | At 0
x | Slice 1
x | OverwriteAt 0 42
x | DeleteAt 0
x | Map Square
x | Filter [GreaterThan 10]
x | ToTuple2 f1 f2
x + #var
```

</td>
</tr>
</table>

#### Program example:
```csharp
WHERE Main
    =
    | StartFrom "Amanda, 40000, 0; John, 20000, 1000; Pauline, 10000, 8000; Rico, 40000, 2000"
    + #Text_raw
    | Split "; "
    | Map [| Split ", " | Person_Finances [At 0] [| At 1 | ToInt] [| At 2 | ToInt]]
    | WriteAverage Savings "Average savings: €"
    | WriteAverage Debt "Average debt: €"

    WHERE PERSON_FINANCES
        - TEXT #Name
        - INT #Savings
        - INT #Debt

    WHERE WriteAverage #Fn #Text_prefix
        =
        | Map #Fn
        | Sum
        | DivideDecimal [#Input_WriteAverage | Length]
        | ToText
        | AddLeft #Text_prefix
        | WriteToConsole
        | StartFrom #Input_WriteAverage
```

