# Neville's Polynomial Interpolation

## Overview

This project implements **Neville's Interpolation Method** from scratch in Python to construct an interpolating polynomial from a given set of data points and evaluate it at specified values.

The implementation uses core Python without relying on external numerical computation libraries such as NumPy or SciPy.

The program constructs the polynomial through a recursive process, represents it using its coefficients, and allows the resulting polynomial to be evaluated at different points.

## Mathematical Background

Polynomial interpolation is a numerical method used to construct a polynomial that passes through a given set of data points.

Given \(n+1\) distinct data points:

$$
(x_0,y_0),(x_1,y_1),\ldots,(x_n,y_n)
$$

the objective is to find a polynomial of degree at most \(n\) that satisfies:

$$
P(x_i)=y_i,\qquad i=0,1,\ldots,n
$$

Neville's method builds the interpolating polynomial recursively, starting with individual data points and progressively combining lower-degree polynomials.

The initial polynomials are:

$$
P_{i,i}(x)=y_i
$$


The recursive relation is:

$$
P_{i,j}(x) =
\frac{(x-x_i)P_{i+1,j}(x) - (x-x_j)P_{i,j-1}(x)}
{x_j-x_i}
$$

where \(i<j\).

By repeatedly applying this relation, the method constructs the polynomial that interpolates all the given data points.
 applying this relation, the method constructs the polynomial that interpolates all the given data points.

## Implementation

The program is implemented in Python and provides three main functions:

### 1. `X_multiply_coefficient(coefficient)`

Multiplies a polynomial by \(x\), using its coefficient representation.

The coefficients are stored in ascending order of powers. This means that the first element represents the constant term, the second represents the coefficient of \(x\), and so on.

### 2. `cal_polynomial(coefficient, x)`

Evaluates a polynomial at a given value of \(x\), using its coefficient representation.

**Parameters:**
- `coefficient`: A list containing the polynomial coefficients in ascending order of powers.
- `x`: The value at which the polynomial is evaluated.

**Returns:** The evaluated polynomial value.

### 3. `Neville_interpolation(Xpoints, Ypoints, x)`

Constructs the interpolating polynomial using Neville's recursive method and evaluates it at the specified value of \(x\).

**Parameters:**
- `Xpoints`: A list of distinct x-coordinates.
- `Ypoints`: A list of corresponding y-coordinates.
- `x`: The point at which the interpolating polynomial is evaluated.

**Returns:** The polynomial's coefficient list and its evaluated value at \(x\).

The implementation also checks that the input coordinate lists have matching lengths, contain finite numerical values, and have distinct x-coordinates.

## Example

Consider the following data points:

| \(x\) | \(y\) |
|---|---:|
| 0 | 1 |
| 1 | 2 |
| 2 | 5 |

We want to construct the interpolating polynomial and evaluate it at \(x=3\).

Applying Neville's interpolation method gives:

$$
P(x)=x^2+1
$$

Evaluating the polynomial at \(x=3\):

$$
P(3)=3^2+1=10
$$

The resulting polynomial passes through all three input points and produces the expected value at the evaluation point.

## What I Learned

Through this project, I gained practical experience implementing a polynomial interpolation algorithm from its mathematical foundations. I developed the recursive procedure myself using core Python, without relying on external numerical libraries.

One of the main aspects of this implementation was working with polynomial coefficient representations and developing operations to manipulate and combine polynomials. This helped me understand how recursive mathematical relations can be translated into algorithms and how polynomial operations can be represented computationally.

I also gained experience organizing intermediate calculations, handling numerical inputs, and separating polynomial construction from polynomial evaluation. Overall, the project strengthened my understanding of interpolation methods and my ability to implement mathematical algorithms independently.

## Requirements

- Python 3.x
- No external libraries are required.

## How to Run

1. Download the repository by clicking **Code → Download ZIP**.
2. Extract the downloaded ZIP file.
3. Open a terminal in the extracted project directory.
4. Run the program:

```bash
python neville_interpolation.py
```

The program will prompt you to enter the interpolation points and the value at which the polynomial should be evaluated. It will display the polynomial coefficients and the corresponding evaluated value.

You can also evaluate the constructed polynomial at additional points using the resulting coefficient list.

## How to Run

1. Download the repository by clicking **Code → Download ZIP**.
2. Extract the downloaded ZIP file.
3. Open a terminal in the extracted project directory.
4. Run the program:

```bash
python neville_interpolation.py
```

The program will prompt you to enter the interpolation points and the value at which the polynomial should be evaluated. It will display the polynomial coefficients and the corresponding evaluated value.

You can also evaluate the constructed polynomial at additional points using the resulting coefficient list.

## Testing

The implementation includes a test using the polynomial \(f(x)=x^2+1\), with three interpolation points.

To run the test, open a terminal in the project directory and execute:

```bash
python -c "from neville_interpolation import test_neville; test_neville()"
```

The test verifies that Neville's method correctly reconstructs the polynomial coefficients and evaluates the polynomial at a specified point. It displays the expected and calculated results, along with the test status.
No external libraries are required to run the test.
