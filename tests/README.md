
## Testing

The project includes automated tests to verify the correctness of the implemented Hermite interpolation method.

The tests cover:
- Interpolation using function and derivative values at repeated nodes.
- Interpolation with decimal-valued coordinates.
- Evaluation of the resulting polynomial at different points.
- Verification of the interpolation conditions.

### Running the Tests

The tests use `pytest`. Install it using:

```bash
pip install pytest
```

Run the tests from the root directory of the project:

```bash
pytest -s -v
```

The test output displays the interpolated polynomial, selected evaluation results, and the status of each test.

Numerical results are verified using assertions with a small tolerance to account for floating-point arithmetic.
