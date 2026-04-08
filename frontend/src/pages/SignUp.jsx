import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import AuthLayout from '../components/auth/AuthLayout';
import Input from '../components/common/Input';
import Select from '../components/common/Select';
import Button from '../components/common/Button';
import { calculateBMI } from '../utils/bmiCalculator';
import { DIET_TYPES, REHAB_GOALS } from '../utils/constants';

const SignUp = () => {
  const navigate = useNavigate();
  const { signup } = useAuth();
  const [formData, setFormData] = useState({
    full_name: '', email: '', password: '', confirmPassword: '',
    age: '', gender: 'Male', height: '', weight: '', bmi: '',
    rehab_goal: 'Knee Injury Recovery', medical_condition: '', injury_level: 5, diet_type: 'Non-Vegetarian'
  });
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    const bmiVal = calculateBMI(formData.weight, formData.height);
    if (bmiVal) setFormData(prev => ({ ...prev, bmi: bmiVal }));
  }, [formData.height, formData.weight]);

  const handleChange = (e) => setFormData({ ...formData, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    if (formData.password !== formData.confirmPassword) return setError("Passwords do not match");

    setIsLoading(true);
    const payload = {
      ...formData,
      age: parseInt(formData.age),
      height: parseFloat(formData.height),
      weight: parseFloat(formData.weight),
      bmi: parseFloat(formData.bmi),
      injury_level: parseInt(formData.injury_level)
    };
    delete payload.confirmPassword;

    const result = await signup(payload);
    if (result.success) navigate('/home');
    else setError(result.error);
    setIsLoading(false);
  };

  return (
    <AuthLayout title="Create Account">
      <form className="space-y-5" onSubmit={handleSubmit}>
        {error && (
          <div className="bg-red-500/10 border border-red-500/50 text-red-400 text-sm p-3 rounded-lg flex items-center gap-2">
            <span className="material-symbols-outlined text-lg">error</span>{error}
          </div>
        )}

        <Input label="Full Name" name="full_name" value={formData.full_name} onChange={handleChange} required />
        <Input label="Email Address" type="email" name="email" value={formData.email} onChange={handleChange} required />
        
        <div className="grid grid-cols-2 gap-4">
          <Input label="Age" type="number" name="age" value={formData.age} onChange={handleChange} required />
          <Select label="Gender" name="gender" value={formData.gender} onChange={handleChange} options={[{value:'Male', label:'Male'}, {value:'Female', label:'Female'}]} required />
        </div>

        <div className="grid grid-cols-2 gap-4">
          <Input label="Height (cm)" type="number" name="height" value={formData.height} onChange={handleChange} required />
          <Input label="Weight (kg)" type="number" name="weight" value={formData.weight} onChange={handleChange} required />
        </div>

        <div className="grid grid-cols-2 gap-4">
          <Input label="BMI" name="bmi" value={formData.bmi} disabled className="opacity-70" />
          <Select label="Diet Type" name="diet_type" value={formData.diet_type} onChange={handleChange} options={DIET_TYPES} required />
        </div>

        <div className="border-t border-white/10 pt-4 mt-4">
          <p className="text-white text-lg font-bold mb-4">Rehab Details</p>
          <Select label="Goal" name="rehab_goal" value={formData.rehab_goal} onChange={handleChange} options={REHAB_GOALS} required />
          <Input label="Condition" name="medical_condition" placeholder="e.g. ACL Tear" value={formData.medical_condition} onChange={handleChange} className="mt-4" required />
          <div className="mt-4">
            <p className="text-white text-base font-medium mb-2">Pain Level: <span className="text-primary">{formData.injury_level}</span></p>
            <input type="range" min="1" max="10" name="injury_level" value={formData.injury_level} onChange={handleChange} className="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer accent-primary" />
          </div>
        </div>

        <div className="grid grid-cols-2 gap-4 border-t border-white/10 pt-4">
          <Input label="Password" type="password" name="password" value={formData.password} onChange={handleChange} required />
          <Input label="Confirm" type="password" name="confirmPassword" value={formData.confirmPassword} onChange={handleChange} required />
        </div>

        <Button type="submit" isLoading={isLoading} className="w-full h-14 mt-4 text-lg">Sign Up</Button>
      </form>
    </AuthLayout>
  );
};

export default SignUp;