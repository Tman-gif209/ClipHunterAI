"use client";

import { useEffect, useState } from "react";
import { supabase } from "../../lib/supabase";

type Upload = {
  id: string;
  filename: string;
  status: string;
  created_at: string;
};

export default function UploadsPage() {
  const [uploads, setUploads] = useState<Upload[]>([]);

  useEffect(() => {
    async function loadUploads() {
      const { data, error } = await supabase
        .from("uploads")
        .select("*")
        .order("created_at", {
          ascending: false,
        });

      if (!error && data) {
        setUploads(data);
      }
    }

    loadUploads();
  }, []);

  return (
    <div className="min-h-screen bg-black text-white p-10">
      <h1 className="text-5xl font-bold mb-8">
        Uploaded Videos
      </h1>

      <div className="space-y-4">

        {uploads.map((upload) => (
          <div
            key={upload.id}
            className="bg-zinc-900 p-6 rounded-xl"
          >
            <h2 className="font-bold text-lg">
              {upload.filename}
            </h2>

            <p className="text-green-400">
              {upload.status}
            </p>

            <p className="text-zinc-500 text-sm">
              {upload.created_at}
            </p>
          </div>
        ))}

      </div>
    </div>
  );
}