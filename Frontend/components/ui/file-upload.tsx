"use client";
import React, { useState } from "react";
import { api } from "@/lib/api";

export function FileUpload() {
  const [file, setFile] = useState<File | null>(null);
  const [role, setRole] = useState<"student" | "recruiter">("student");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState("");

  const handleUpload = async () => {
    if (!file) {
      setError("Please select a file first");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      if (role === "student") {
        await api.studentUpload(file);
        const analysis = await api.getStudentAnalysis();
        setResult(analysis);
      } else {
        await api.recruiterUpload(file);
        const analysis = await api.getRecruiterAnalysis();
        setResult(analysis);
      }
    } catch (err: any) {
      setError(err.message || "Failed to analyze resume");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="w-full max-w-xl mx-auto bg-black/60 backdrop-blur-xl border border-white/10 rounded-xl p-6 text-white shadow-2xl z-20 relative mt-10">
      <h2 className="text-2xl font-bold mb-4 bg-clip-text text-transparent bg-gradient-to-r from-purple-400 to-blue-400">
        Resume Analyzer
      </h2>
      
      <div className="flex gap-4 mb-6">
        <label className="flex items-center space-x-2 cursor-pointer">
          <input
            type="radio"
            checked={role === "student"}
            onChange={() => setRole("student")}
            className="form-radio text-purple-500 bg-white/5 border-white/20"
          />
          <span className="text-sm">Student Mode</span>
        </label>
        <label className="flex items-center space-x-2 cursor-pointer">
          <input
            type="radio"
            checked={role === "recruiter"}
            onChange={() => setRole("recruiter")}
            className="form-radio text-blue-500 bg-white/5 border-white/20"
          />
          <span className="text-sm">Recruiter Mode</span>
        </label>
      </div>

      <div className="mb-6">
        <label className="block text-sm font-medium mb-2 text-white/70">
          Upload PDF Resume
        </label>
        <input
          type="file"
          accept=".pdf,.doc,.docx"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          className="block w-full text-sm text-gray-300
            file:mr-4 file:py-2 file:px-4
            file:rounded-md file:border-0
            file:text-sm file:font-semibold
            file:bg-purple-600 file:text-white
            hover:file:bg-purple-700
            bg-white/5 rounded-md border border-white/10 p-2 cursor-pointer transition"
        />
      </div>

      <button
        onClick={handleUpload}
        disabled={loading || !file}
        className="w-full py-2 bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-500 hover:to-blue-500 rounded-lg font-semibold transition-all shadow-lg disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {loading ? "Analyzing..." : "Analyze Resume"}
      </button>

      {error && (
        <div className="mt-4 p-3 bg-red-500/20 border border-red-500/50 rounded text-red-200 text-sm">
          {error}
        </div>
      )}

      {result && (
        <div className="mt-6 p-4 bg-white/5 rounded-lg border border-white/10 max-h-96 overflow-y-auto">
          <h3 className="font-bold mb-2 border-b border-white/10 pb-2">Analysis Results</h3>
          <pre className="text-xs text-white/80 whitespace-pre-wrap font-mono">
            {JSON.stringify(result, null, 2)}
          </pre>
        </div>
      )}
    </div>
  );
}
