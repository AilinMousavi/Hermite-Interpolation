# Hermite Interpolation Using Newton's Divided Differences

## Overview

This project implements **Hermite interpolation** using Newton's divided differences. It constructs an interpolation polynomial from given function values and derivative information at specified points, and evaluates the resulting polynomial at a user-defined point.

The implementation uses a recursive approach to calculate divided differences, including cases involving repeated interpolation nodes.

Developed as part of the *Scientific Computing* course.

## Theoretical Background

### 1. Hermite Interpolation

Polynomial interpolation aims to construct a polynomial that passes through a given set of data points. In Hermite interpolation, additional information about the derivatives of the function at the interpolation points is also incorporated.

Given a function \(f(x)\), the objective is to construct a polynomial \(P_n(x)\) satisfying:

$$
P_n^{(k)}(x_i)=f^{(k)}(x_i)
$$

for the available derivative orders \(k=0,1,\ldots,m_i-1\), where \(m_i\) represents the number of available function and derivative values at \(x_i\).

The resulting polynomial satisfies the specified interpolation conditions and has degree at most:

$$
n=\sum_{i=0}^{r-1}m_i-1
$$

where \(r\) is the number of distinct interpolation points.

### 2. Newton's Divided Differences

The interpolation polynomial can be expressed in Newton's form:

$$
P_n(x)=f[t_0]+
\sum_{i=1}^{n} f[t_0,\ldots,t_i]
\prod_{j=0}^{i-1}(x-t_j)
$$

Here, $f[t_0,\ldots,t_i]$ represents the divided differences used as the coefficients of the interpolation polynomial.

For distinct nodes, divided differences are calculated recursively:

$$
f[t_0,\ldots,t_k] = \frac{f[t_0,\ldots,t_{k-1}]-f[t_1,\ldots,t_k]}{t_0-t_k}
$$

### 3. Repeated Nodes

To incorporate derivative information, interpolation nodes are repeated according to the number of available function and derivative values.

For repeated nodes, the divided differences are defined as:

$$
f[\underbrace{x,\ldots,x}_{k+1}]
=
\frac{f^{(k)}(x)}{k!}
$$

### 3. Repeated Nodes

To incorporate derivative information, interpolation nodes are repeated according to the number of available function and derivative values.

For repeated nodes, the divided differences are defined as:

$$
f[\underbrace{x,\ldots,x}_{k+1}]
=
\frac{f^{(k)}(x)}{k!}
$$

For example, the repeated-node sequence

$$
T=[x_0,x_0,x_0,x_1,x_1]
$$

incorporates the following conditions:

$$
P(x_0)=f(x_0), \quad
P'(x_0)=f'(x_0), \quad
P''(x_0)=f''(x_0)
$$

$$
P(x_1)=f(x_1), \quad
P'(x_1)=f'(x_1)
$$

This allows the Newton interpolation formula to accommodate both function and derivative information within a unified framework.

## Implementation Approach

The program follows these main steps:

1. Collects the interpolation points and their corresponding function and derivative values.
2. Constructs a sequence of repeated nodes based on the available information at each point.
3. Calculates divided differences recursively, handling both distinct and repeated nodes.
4. Uses the calculated divided differences as coefficients to construct the Newton interpolation polynomial.
5. Evaluates the polynomial at a user-specified point.

The recursive implementation follows the mathematical recurrence relation directly, providing a straightforward way to calculate the required divided differences.

## Example

Consider the following interpolation data:

| Point | Function information |
|---|---|
| \(x=0\) | \(f(0)=1,\ f'(0)=2,\ f''(0)=-4\) |
| \(x=1\) | \(f(1)=2,\ f'(1)=3\) |

The corresponding repeated-node sequence is:

$$
T=[0,0,0,1,1]
$$

The resulting interpolation polynomial is:

$$
P_4(x)=1+2x-2x^2-x^3+2x^4
$$

For an evaluation point of \(x=0.5\):

$$
P_4(0.5)=1.5
$$

## Requirements

- Python 3
- No external libraries are required.

## Usage

Run the program using:

```bash
python main.py
```

Enter the number of distinct interpolation points, their coordinates, and the available function and derivative values when prompted. Then provide the point at which the polynomial should be evaluated.

## Testing

Automated tests are provided using `pytest`.

Install pytest:

```bash
pip install pytest
```

Run the tests from the project directory:

```bash
pytest
```## Testing

A built-in testing function is included in `main.py` to verify the correctness of the interpolation implementation.

The tests cover two examples:

1. **Original example:** Hermite interpolation using function values and first- and second-order derivative information.
2. **Decimal-coordinate example:** Hermite interpolation using non-integer interpolation points.

For each example, the testing function:
- Constructs the repeated-node sequence.
- Calculates the Newton interpolation coefficients.
- Displays the resulting interpolation polynomial.
- Evaluates the polynomial at several points.
- Compares the calculated results with their expected values using a numerical tolerance.

### Running the Tests

Execute the following command from the project directory:

```bash
python main.py --test
```

The output displays the interpolation polynomial, evaluation results, and the status of each test.

No external Python libraries are required.

## What I Learned

Through this project, I gained experience in:

- Understanding polynomial interpolation and the mathematical foundations of Hermite interpolation.
- Working with Newton's divided differences and repeated interpolation nodes.
- Translating mathematical recurrence relations into recursive algorithms.
- Implementing Hermite interpolation in Python from scratch.
- Constructing and evaluating polynomials using computed interpolation coefficients.

