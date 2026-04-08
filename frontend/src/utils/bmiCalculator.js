/**
 * Calculates Body Mass Index (BMI).
 * @param {string|number} weight - Weight in Kilograms (kg)
 * @param {string|number} height - Height in Centimeters (cm)
 * @returns {string} BMI formatted to 1 decimal place (e.g., "22.5") or "" if invalid.
 */
export const calculateBMI = (weight, height) => {
  const w = parseFloat(weight);
  const h = parseFloat(height);

  if (!w || !h || h === 0) return "";

  // Formula: kg / (m^2)
  const heightInMeters = h / 100;
  const bmi = w / (heightInMeters * heightInMeters);

  return bmi.toFixed(1);
};

/**
 * Returns the category for a given BMI.
 * @param {string|number} bmi 
 * @returns {string} Category string
 */
export const getBMICategory = (bmi) => {
  const value = parseFloat(bmi);
  if (!value) return "";

  if (value < 18.5) return "Underweight";
  if (value >= 18.5 && value < 24.9) return "Healthy Weight";
  if (value >= 25 && value < 29.9) return "Overweight";
  return "Obese";
};