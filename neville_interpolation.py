
import math


def X_multiply_coefficient(coefficient):
    """
    Multiply a polynomial by x.

    Coefficients are stored in ascending order of powers.
    For example, [a0, a1] becomes [0, a0, a1].
    """
    return [0.0] + list(coefficient)


def cal_polynomial(coefficient, x):
    """
    Evaluate a polynomial at a given value of x.

    Coefficients are stored in ascending order of powers.
    """
    answer = 0.0

    for i, value in enumerate(coefficient):
        answer += value * x ** i

    return answer


def _combine_polynomials(poly1, poly2, scale1=1.0, scale2=-1.0):
    """Combine two coefficient vectors, allowing different lengths."""
    size = max(len(poly1), len(poly2))
    result = []

    for i in range(size):
        a = poly1[i] if i < len(poly1) else 0.0
        b = poly2[i] if i < len(poly2) else 0.0
        result.append(scale1 * a + scale2 * b)

    return result


def Neville_interpolation(Xpoints, Ypoints, x):
    """
    Construct the interpolating polynomial using Neville's
    recursive interpolation relation.

    Parameters:
        Xpoints: Distinct x-coordinates of the data points.
        Ypoints: Corresponding y-coordinates.
        x: Point at which the interpolating polynomial is evaluated.

    Returns:
        Co_vector: Coefficients of the interpolating polynomial,
                   in ascending order of powers.
        answer: Value of the polynomial at x.
    """
    if len(Xpoints) != len(Ypoints):
        raise ValueError("Xpoints and Ypoints must have equal lengths.")

    if len(Xpoints) == 0:
        raise ValueError("At least one data point is required.")

    if not all(math.isfinite(value) for value in Xpoints):
        raise ValueError("All x-coordinates must be finite.")

    if not all(math.isfinite(value) for value in Ypoints):
        raise ValueError("All y-coordinates must be finite.")

    if not math.isfinite(x):
        raise ValueError("The evaluation point must be finite.")

    if len(set(Xpoints)) != len(Xpoints):
        raise ValueError("All x-coordinates must be distinct.")

    n = len(Xpoints)

    # Initialize the first level with constant polynomials.
    previous_level = [[float(y)] for y in Ypoints]

    # Build interpolating polynomials of increasing degree.
    for degree in range(1, n):
        current_level = []

        for j in range(n - degree):
            left = _combine_polynomials(
                X_multiply_coefficient(previous_level[j + 1]),
                previous_level[j + 1],
                scale2=-Xpoints[j]
            )

            right = _combine_polynomials(
                X_multiply_coefficient(previous_level[j]),
                previous_level[j],
                scale2=-Xpoints[j + degree]
            )

            denominator = Xpoints[j + degree] - Xpoints[j]

            numerator = _combine_polynomials(left, right)

            current_polynomial = [
                value / denominator for value in numerator
            ]

            current_level.append(current_polynomial)

        previous_level = current_level

    Co_vector = previous_level[0]
    answer = cal_polynomial(Co_vector, x)

    return Co_vector, answer


def test_neville():
    """Test interpolation using the polynomial f(x) = x^2 + 1."""
    Xpoints = [0.0, 1.0, 2.0]
    Ypoints = [1.0, 2.0, 5.0]

    coefficients, answer = Neville_interpolation(
        Xpoints, Ypoints, 3.0
    )

    # Expected polynomial: 1 + x^2
    expected_coefficients = [1.0, 0.0, 1.0]

    for actual, expected in zip(coefficients, expected_coefficients):
        assert math.isclose(actual, expected, abs_tol=1e-9)

    # Expected value at x = 3 is 10.
    assert math.isclose(answer, 10.0, abs_tol=1e-9)

    print("All Neville interpolation tests passed!")


def main():
    print("Polynomial Interpolation Using Neville's Method")

    try:
        x = float(input("Enter the value of x: "))

        Xpoints = [
            float(value)
            for value in input("Enter Xpoints separated by spaces: ").split()
        ]

        Ypoints = [
            float(value)
            for value in input("Enter Ypoints separated by spaces: ").split()
        ]

        Co_vector, answer = Neville_interpolation(
            Xpoints, Ypoints, x
        )

        print("The coefficient vector is:", Co_vector)
        print("P(x) is:", answer)

        while True:
            samefun = input(
                "Would you like to interpolate another point "
                "of the same function? (y/n): "
            ).strip().lower()

            if samefun != "y":
                break

            newX = float(input("Enter the new value of x: "))
            print("P(x) is:", cal_polynomial(Co_vector, newX))

    except (ValueError, TypeError) as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
