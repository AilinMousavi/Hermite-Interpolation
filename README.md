# Hermite Interpolation Using Newton's Divided Differences

## Overview

This project implements **Hermite interpolation** using Newton's divided differences. It constructs an interpolation polynomial from given function values and derivative information at specified points, and evaluates the resulting polynomial at user-defined points.

Divided differences are computed recursively, including the cases involving repeated interpolation nodes.

Developed as part of the *Scientific Computing* course.

## Theoretical Background

### 1. Hermite Interpolation

Polynomial interpolation constructs a polynomial that passes through a given set of data points. Hermite interpolation also incorporates information about the derivatives of the function at those points.

Given a function $f(x)$, the goal is to construct a polynomial $P_n(x)$ satisfying

$$
P_n^{(k)}(x_i) = f^{(k)}(x_i)
$$

for $k = 0, 1, \ldots, m_i - 1$, where $m_i$ is the number of available function and derivative values at $x_i$.

The resulting polynomial has degree at most

$$
n = \sum_{i=0}^{r-1} m_i - 1
$$

where $r$ is the number of distinct interpolation points.

### 2. Newton's Divided Differences

The interpolation polynomial can be written in Newton's form:

$$
P_n(x) = f[t_0] + \sum_{i=1}^{n} f[t_0, \ldots, t_i] \prod_{j=0}^{i-1} (x - t_j)
$$

Here, $f[t_0, \ldots, t_i]$ denotes the divided differences, which serve as the coefficients of the polynomial.

For distinct nodes, divided differences are computed recursively:

$$
f[t_0, \ldots, t_k] = \frac{f[t_0, \ldots, t_{k-1}] - f[t_1, \ldots, t_k]}{t_0 - t_k}
$$

### 3. Repeated Nodes

To incorporate derivative information, each interpolation node is repeated according to the number of function and derivative values available at that point.

For repeated nodes, the divided difference is defined as

$$
f[\underbrace{x, \ldots, x}_{k+1}] = \frac{f^{(k)}(x)}{k!}
$$

For example, the repeated-node sequence

$$
T = [x_0, x_0, x_0, x_1, x_1]
$$

incorporates the following conditions:

$$
P(x_0) = f(x_0), \quad P'(x_0) = f'(x_0), \quad P''(x_0) = f''(x_0)
$$

$$
P(x_1) = f(x_1), \quad P'(x_1) = f'(x_1)
$$

This allows the Newton interpolation formula to handle both function values and derivative information within a single framework.

## Implementation Approach

The program follows these main steps:

1. Collects the interpolation points and their corresponding function and derivative values.
2. Builds a sequence of repeated nodes based on the information available at each point.
3. Computes divided differences recursively, handling both distinct and repeated nodes.
4. Uses the divided differences as coefficients to construct the Newton interpolation polynomial.
5. Evaluates the polynomial at user-specified points.

The recursive implementation follows the mathematical recurrence relation directly, which makes the code easy to compare with the theory.

## Example

Consider the following interpolation data:

| Point | Function information |
|---|---|
| $x = 0$ | $f(0) = 1$, $f'(0) = 2$, $f''(0) = -4$ |
| $x = 1$ | $f(1) = 2$, $f'(1) = 3$ |

The corresponding repeated-node sequence is

$$
T = [0, 0, 0, 1, 1]
$$

and the resulting interpolation polynomial is

$$
P_4(x) = 1 + 2x - 2x^2 - x^3 + 2x^4
$$

Evaluating at $x = 0.5$ gives

$$
P_4(0.5) = 1.5
$$

## Requirements

- Python 3
- No external libraries required

## Usage

Run the program with:

```bash
python main.py
```

When prompted, enter the number of distinct interpolation points, their coordinates, and the available function and derivative values. Then enter a point at which to evaluate the polynomial.

You can evaluate the same polynomial at multiple points without re-entering the interpolation data.

## Testing

`main.py` includes a built-in testing function that verifies the implementation on two examples:

1. **Original example:** Hermite interpolation using function values along with first- and second-order derivatives.
2. **Decimal-coordinate example:** Hermite interpolation using non-integer interpolation points.

For each example, the testing function:

- Builds the repeated-node sequence.
- Computes the Newton interpolation coefficients.
- Displays the resulting interpolation polynomial.
- Evaluates the polynomial at several points.
- Compares the results with the expected values using a numerical tolerance.

### Running the Tests

From the project directory, run:

```bash
python main.py --test
```

The output shows the interpolation polynomial, the evaluation results, and the pass/fail status of each test.

## What I Learned

Through this project, I gained experience in:

- Understanding polynomial interpolation and the mathematical foundations of Hermite interpolation.
- Working with Newton's divided differences and repeated interpolation nodes.
- Translating mathematical recurrence relations into recursive algorithms.
- Implementing Hermite interpolation in Python from scratch.
- Constructing the interpolation polynomial
