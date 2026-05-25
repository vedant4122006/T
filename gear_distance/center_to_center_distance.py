#!/usr/bin/env python3
"""
=============================================================================
  Roller Chain Drive — Center Distance Calculator (Metric)
=============================================================================
  Standard:  ISO/DIN approximation formula for chain drive center distance.
  Precision: Uses math.pi (IEEE 754 double-precision) — no hardcoded Pi.
  Usage:     python chain_drive_calculator.py
=============================================================================
"""

import math
import os


# ---------------------------------------------------------------------------
# DISPLAY HELPERS
# ---------------------------------------------------------------------------

def clear_screen() -> None:
    """Clear the terminal for a clean presentation on any OS."""
    os.system("cls" if os.name == "nt" else "clear")


def print_banner() -> None:
    """Print the application header banner."""
    banner = r"""
╔══════════════════════════════════════════════════════════════════╗
║        ROLLER CHAIN DRIVE — CENTER DISTANCE CALCULATOR           ║
║        ISO / DIN Approximation Formula (Metric - mm)             ║
╚══════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_separator(char: str = "─", width: int = 66) -> None:
    """Print a horizontal separator line."""
    print(char * width)


# ---------------------------------------------------------------------------
# INPUT VALIDATION
# ---------------------------------------------------------------------------

def prompt_float(prompt_text: str, min_val: float = 0.0) -> float:
    while True:
        try:
            value = float(input(f"  {prompt_text}: ").strip())
            if value <= min_val:
                print(f"    ✖  Value must be greater than {min_val}. Please try again.\n")
                continue
            return value
        except ValueError:
            print("    ✖  Invalid input — please enter a numeric value (e.g., 12.7).\n")


def prompt_int(prompt_text: str, min_val: int = 1) -> int:
    while True:
        try:
            raw = input(f"  {prompt_text}: ").strip()
            if "." in raw:
                raise ValueError("Integer required — do not use a decimal point.")
            value = int(raw)
            if value < min_val:
                print(f"    ✖  Value must be at least {min_val}. Please try again.\n")
                continue
            return value
        except ValueError as exc:
            print(f"    ✖  Invalid input — {exc}. Please enter a whole number (e.g., 17).\n")


# ---------------------------------------------------------------------------
# CORE ENGINEERING CALCULATION
# ---------------------------------------------------------------------------

def calculate_center_distance(
    pitch: float,
    teeth_small: int,
    teeth_large: int,
    chain_links: int,
) -> dict:
    
    p  = pitch
    N1 = teeth_small
    N2 = teeth_large
    L  = chain_links

    sum_term = L - (N1 + N2) / 2.0
    discriminant = sum_term**2 - (2.0 * (N2 - N1)**2) / math.pi**2

    if discriminant < 0.0:
        raise ValueError(
            "The discriminant is negative — this chain configuration is "
            "geometrically impossible. Check that L is long enough for the "
            "given sprocket tooth counts."
        )

    Cp = 0.25 * (sum_term + math.sqrt(discriminant))
    C_theoretical = Cp * p
    C_practical = C_theoretical * 0.994

    return {
        "p":              p,
        "N1":             N1,
        "N2":             N2,
        "L":              L,
        "sum_term":       sum_term,
        "discriminant":   discriminant,
        "Cp":             Cp,
        "C_theoretical":  C_theoretical,
        "C_practical":    C_practical,
        "pi_value":       math.pi,
    }


# ---------------------------------------------------------------------------
# RESULTS DISPLAY
# ---------------------------------------------------------------------------

def display_results(results: dict) -> None:
    p  = results["p"]
    N1 = results["N1"]
    N2 = results["N2"]
    L  = results["L"]

    print()
    print_separator("═")
    print("  RESULTS")
    print_separator("═")

    print()
    print("  ● INPUT CONFIRMATION")
    print_separator()
    print(f"    Chain Pitch (p)                    : {p} mm")
    print(f"    Smaller Sprocket Teeth (N1)        : {N1} teeth")
    print(f"    Larger  Sprocket Teeth (N2)        : {N2} teeth")
    print(f"    Chain Length (L)                   : {L} links")

    print()
    print("  ● PRECISION STATEMENT")
    print_separator()
    print(
        "    Calculation performed using standard IEEE 754 double-precision\n"
        f"    Pi (math.pi) = {results['pi_value']:.16f}"
    )

    print()
    print("  ● INTERMEDIATE WORKING VALUES  (for verification)")
    print_separator()
    print(f"    Adjusted Link Term  [L − (N1+N2)/2] : {results['sum_term']:.6f} pitches")
    print(f"    Discriminant        [√ argument]     : {results['discriminant']:.6f}")
    print(f"    Center Distance in Pitches (Cp)      : {results['Cp']:.6f} pitches")

    print()
    print("  ● CENTER DISTANCE")
    print_separator()
    print(f"    Theoretical Center Distance (C)        : {results['C_theoretical']:.6f} mm")
    print(f"    Practical Mounting Distance (C × 0.994): {results['C_practical']:.6f} mm")
    print()
    print("    ℹ  The practical distance accounts for the required −0.6%")
    print("       slack allowance per standard chain drive installation practice.")

    print()
    print_separator("═")
    print()


# ---------------------------------------------------------------------------
# MAIN ENTRY POINT
# ---------------------------------------------------------------------------

def main() -> None:
    clear_screen()
    print_banner()

    while True:
        print("  Enter the chain drive parameters below.")
        print("  (Type Ctrl+C at any time to exit.)\n")

        try:
            pitch = prompt_float(
                "Chain Pitch, p  (e.g., 12.7 for ISO 08B chain, in mm)"
            )
            teeth_small = prompt_int(
                "Number of teeth on the SMALLER sprocket, N1  (e.g., 17)",
                min_val=6,
            )
            teeth_large = prompt_int(
                "Number of teeth on the LARGER  sprocket, N2  (e.g., 34)",
                min_val=6,
            )

            if teeth_large < teeth_small:
                print("\n    ⚠  N2 < N1: swapping values so N1 = smaller, N2 = larger.\n")
                teeth_small, teeth_large = teeth_large, teeth_small

            chain_links = prompt_int(
                "Total number of chain links, L  (e.g., 100)",
                min_val=1,
            )

        except KeyboardInterrupt:
            print("\n\n  Exiting. Goodbye.\n")
            break

        try:
            results = calculate_center_distance(
                pitch=pitch,
                teeth_small=teeth_small,
                teeth_large=teeth_large,
                chain_links=chain_links,
            )
        except ValueError as exc:
            print(f"\n  ✖  Calculation error: {exc}\n")
            print("     Please re-enter the parameters with a valid chain length.\n")
            print_separator()
            continue

        display_results(results)

        try:
            again = input("  Run another calculation? [y / N]: ").strip().lower()
        except KeyboardInterrupt:
            print("\n\n  Exiting. Goodbye.\n")
            break

        if again in ("y", "yes"):
            clear_screen()
            print_banner()
        else:
            print("\n  Exiting. Goodbye.\n")
            break


if __name__ == "__main__":
    main()