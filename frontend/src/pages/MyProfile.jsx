import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import Input from '../components/common/Input';
import Select from '../components/common/Select';
import Button from '../components/common/Button';
import { calculateBMI } from '../utils/bmiCalculator';
import { DIET_TYPES, REHAB_GOALS } from '../utils/constants';

const MyProfile = () => {
  const { user, updateProfile, logout } = useAuth();
  const navigate = useNavigate();
  
  // Initialize form with user data, ensuring default values to prevent uncontrolled inputs
  const [formData, setFormData] = useState({
    full_name: '', email: '', age: '', gender: '', height: '', weight: '', bmi: '',
    rehab_goal: '', medical_condition: '', injury_level: 5, diet_type: ''
  });
  
  const [isLoading, setIsLoading] = useState(false);
  const [message, setMessage] = useState({ type: '', text: '' });

  // Load user data into form when user context is ready
  useEffect(() => {
    if (user) {
      setFormData({
        full_name: user.full_name || '',
        email: user.email || '',
        age: user.age || '',
        gender: user.gender || 'Male',
        height: user.height || '',
        weight: user.weight || '',
        bmi: user.bmi || '',
        rehab_goal: user.rehab_goal || '',
        medical_condition: user.medical_condition || '',
        injury_level: user.injury_level || 5,
        diet_type: user.diet_type || ''
      });
    }
  }, [user]);

  // Auto-calculate BMI when height/weight changes
  useEffect(() => {
    const bmiVal = calculateBMI(formData.weight, formData.height);
    if (bmiVal) setFormData(prev => ({ ...prev, bmi: bmiVal }));
  }, [formData.height, formData.weight]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSave = async () => {
    setIsLoading(true);
    setMessage({ type: '', text: '' });

    // Prepare payload (ensure numbers are sent as numbers)
    const payload = {
      ...formData,
      age: parseInt(formData.age),
      height: parseFloat(formData.height),
      weight: parseFloat(formData.weight),
      bmi: parseFloat(formData.bmi),
      injury_level: parseInt(formData.injury_level)
    };

    const res = await updateProfile(payload);
    
    if (res.success) {
      setMessage({ type: 'success', text: 'Profile updated successfully!' });
      // Scroll to top to see message
      window.scrollTo(0, 0);
    } else {
      setMessage({ type: 'error', text: res.error || 'Failed to update profile.' });
    }
    setIsLoading(false);
  };

  return (
    <div className="max-w-4xl mx-auto space-y-8 animate-fade-in pb-10">
      <div className="flex items-center justify-between">
        <h1 className="text-4xl font-black text-white">Account Settings</h1>
        <Button variant="danger" onClick={() => { logout(); navigate('/login'); }} className="h-10 px-4 text-sm">
          Logout
        </Button>
      </div>

      {/* Success/Error Message Banner */}
      {message.text && (
        <div className={`p-4 rounded-lg flex items-center gap-3 ${
          message.type === 'success' ? 'bg-green-500/10 border border-green-500/50 text-green-400' : 'bg-red-500/10 border border-red-500/50 text-red-400'
        }`}>
          <span className="material-symbols-outlined text-xl">
            {message.type === 'success' ? 'check_circle' : 'error'}
          </span>
          <span className="font-medium">{message.text}</span>
        </div>
      )}

      {/* Header Card (Avatar) */}
      <div className="flex items-center gap-6 p-6 rounded-xl border border-white/10 bg-white/5">
        <div className="size-24 rounded-full bg-gradient-to-br from-primary to-emerald-700 flex items-center justify-center text-4xl font-bold text-[#10221e] border-4 border-[#10221e]">
          {user?.full_name?.charAt(0).toUpperCase()}
        </div>
        <div>
          <p className="text-2xl font-bold text-white">{user?.full_name}</p>
          <p className="text-white/60">{user?.email}</p>
        </div>
      </div>

      {/* Form Container */}
      <div className="rounded-xl border border-white/10 bg-white/5 p-8">
        
        {/* Section 1: Personal Details */}
        <h2 className="text-xl font-bold text-white mb-6 border-b border-white/10 pb-2">Personal Details</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <Input label="Full Name" name="full_name" value={formData.full_name} onChange={handleChange} />
          
          <div className="opacity-60 cursor-not-allowed">
             <Input label="Email" value={formData.email} disabled />
          </div>
          
          <Input label="Age" type="number" name="age" value={formData.age} onChange={handleChange} />
          
          <Select 
            label="Gender" 
            name="gender" 
            value={formData.gender} 
            onChange={handleChange} 
            options={[
              {value: 'Male', label: 'Male'}, 
              {value: 'Female', label: 'Female'}, 
              {value: 'Other', label: 'Other'}
            ]} 
          />
          
          <Input label="Height (cm)" type="number" name="height" value={formData.height} onChange={handleChange} />
          <Input label="Weight (kg)" type="number" name="weight" value={formData.weight} onChange={handleChange} />
          
          <div className="opacity-60 cursor-not-allowed">
             <Input label="BMI" value={formData.bmi} disabled />
          </div>

          <Select 
            label="Diet Type" 
            name="diet_type" 
            value={formData.diet_type} 
            onChange={handleChange} 
            options={DIET_TYPES} 
          />
        </div>

        {/* Section 2: Rehab Details */}
        <h2 className="text-xl font-bold text-white mt-8 mb-6 border-b border-white/10 pb-2">Rehab Details</h2>
        
        <div className="grid grid-cols-1 gap-6">
          <Select 
            label="Goal" 
            name="rehab_goal" 
            value={formData.rehab_goal} 
            onChange={handleChange} 
            options={REHAB_GOALS} 
          />
          
          <Input 
            label="Condition" 
            name="medical_condition" 
            value={formData.medical_condition} 
            onChange={handleChange} 
          />
          
          <div className="mt-2">
            <div className="flex justify-between mb-2">
              <label className="text-gray-900 dark:text-white text-base font-medium">Pain Level</label>
              <span className="text-primary font-bold">{formData.injury_level} / 10</span>
            </div>
            <input 
              type="range" 
              min="1" max="10" 
              name="injury_level" 
              value={formData.injury_level} 
              onChange={handleChange} 
              className="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer accent-primary"
            />
            <div className="flex justify-between text-xs text-gray-500 mt-1">
              <span>Mild</span>
              <span>Severe</span>
            </div>
          </div>
        </div>

        <div className="mt-10 flex justify-end">
          <Button onClick={handleSave} isLoading={isLoading} className="h-12 px-8 text-lg">
            Update Profile
          </Button>
        </div>
      </div>
    </div>
  );
};

export default MyProfile;