// Utility functions to connect to the Flask Backend

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:5000";

export const api = {
  // Role Selection
  selectRole: async (role: "recruiter" | "student") => {
    const res = await fetch(API_BASE_URL + "/select-role", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ role }),
    });
    return res.json();
  },

  // Recruiter APIs
  recruiterUpload: async (file: File, targetRole: string = "Data Scientist") => {
    const formData = new FormData();
    formData.append("file", file);
    formData.append("target_role", targetRole);

    const res = await fetch(API_BASE_URL + "/recruiter/upload", {
      method: "POST",
      body: formData,
    });
    return res.json();
  },

  getRecruiterAnalysis: async () => {
    const res = await fetch(API_BASE_URL + "/recruiter/analysis");
    if (!res.ok) throw new Error("No analysis found");
    return res.json();
  },

  // Student APIs
  studentUpload: async (file: File) => {
    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch(API_BASE_URL + "/student/upload", {
      method: "POST",
      body: formData,
    });
    return res.json();
  },

  getStudentAnalysis: async () => {
    const res = await fetch(API_BASE_URL + "/student/analysis");
    if (!res.ok) throw new Error("No analysis found");
    return res.json();
  },
};
