export const EXERCISE_LIST = [
  // --- LEG & KNEE ---
  {
    id: 'seated_leg_raise_left',
    name: "Seated Leg Raise (Left)", // Must match Backend Dispatcher
    image: "seated_leg_raise_left",  // Must match filename in public/assets/exercises/ (without .png)
    category: "Legs"
  },
  {
    id: 'seated_leg_raise_right',
    name: "Seated Leg Raise (Right)",
    image: "seated_leg_raise_right",
    category: "Legs"
  },
  {
    id: 'assisted_seated_leg_raise_left',
    name: "Assisted Seated Leg Raise (Left)",
    image: "assisted_seated_leg_raise_left",
    category: "Legs"
  },
  {
    id: 'assisted_seated_leg_raise_right',
    name: "Assisted Seated Leg Raise (Right)",
    image: "assisted_seated_leg_raise_right",
    category: "Legs"
  },
  {
    id: 'supine_straight_leg_raise_left',
    name: "Supine Straight Leg Raise (Left)",
    image: "supine_straight_leg_raise_left",
    category: "Core/Legs"
  },
  {
    id: 'supine_straight_leg_raise_right',
    name: "Supine Straight Leg Raise (Right)",
    image: "supine_straight_leg_raise_right",
    category: "Core/Legs"
  },
  {
    id: 'supine_heel_slide_left',
    name: "Supine Heel Slide (Left)",
    image: "supine_heel_slide_left",
    category: "Legs"
  },
  {
    id: 'supine_heel_slide_right',
    name: "Supine Heel Slide (Right)",
    image: "supine_heel_slide_right",
    category: "Legs"
  },

  // --- ARM & SHOULDER ---
  {
    id: 'seated_arm_raise_left',
    name: "Seated Arm Raise (Left)",
    image: "seated_arm_raise_left",
    category: "Arms"
  },
  {
    id: 'seated_arm_raise_right',
    name: "Seated Arm Raise (Right)",
    image: "seated_arm_raise_right",
    category: "Arms"
  },
  {
    id: 'standing_arm_abduction_left',
    name: "Standing Arm Abduction with Weight (Left)",
    image: "standing_arm_abduction_with_weight_left",
    category: "Shoulders"
  },
  {
    id: 'standing_arm_abduction_right',
    name: "Standing Arm Abduction with Weight (Right)",
    image: "standing_arm_abduction_with_weight_right",
    category: "Shoulders"
  },
  {
    id: 'band_rotation_left',
    name: "Band Shoulder External Rotation (Left)",
    image: "band_shoulder_external_rotation_left",
    category: "Shoulders"
  },
  {
    id: 'band_rotation_right',
    name: "Band Shoulder External Rotation (Right)",
    image: "band_shoulder_external_rotation_right",
    category: "Shoulders"
  },
  {
    id: 'pendulum_swing_left',
    name: "Pendulum Shoulder Swing (Left)",
    image: "pendulum_shoulder_swing_left",
    category: "Shoulders"
  },
  {
    id: 'pendulum_swing_right',
    name: "Pendulum Shoulder Swing (Right)",
    image: "pendulum_shoulder_swing_right",
    category: "Shoulders"
  },

  // --- ADVANCED ---
  {
    id: 'squats',
    name: "Squats",
    image: "squats",
    category: "Full Body"
  },
  {
    id: 'lunges',
    name: "Lunges",
    image: "lunges",
    category: "Legs"
  },
  {
    id: 'warrior_pose',
    name: "Warrior Pose",
    image: "warrior_pose",
    category: "Balance"
  }
];

export const DIET_TYPES = [
  { value: 'Vegetarian', label: 'Vegetarian' },
  { value: 'Non-Vegetarian', label: 'Non-Vegetarian' },
  { value: 'Eggetarian', label: 'Eggetarian' },
  { value: 'Vegan', label: 'Vegan' },
];

export const REHAB_GOALS = [
  { value: 'Knee Injury Recovery', label: 'Knee Injury Recovery' },
  { value: 'Shoulder Mobility', label: 'Shoulder Mobility' },
  { value: 'Back Pain Relief', label: 'Back Pain Relief' },
  { value: 'General Strength', label: 'General Strength' },
];