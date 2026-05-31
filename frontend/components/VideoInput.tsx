'use client';

import React, { useState } from 'react';
import { ingestVideos, VideoMetadata } from '../lib/api';

export default function VideoInput() {
    const [youtubeUrl, setYoutubeUrl] = useState('');
    const [instagramUrl, setInstagramUrl] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [results, setResults] = useState<VideoMetadata[] | null>(null);

    const validate = () => {
        if (!youtubeUrl.trim() || !instagramUrl.trim()) {
            return "Both URLs are required.";
        }
        if (youtubeUrl === instagramUrl) {
            return "Duplicate URLs are not allowed.";
        }
        if (!/(youtube\.com|youtu\.be)/.test(youtubeUrl)) {
            return "Invalid YouTube URL format.";
        }
        if (!/instagram\.com\/reel\//.test(instagramUrl)) {
            return "Invalid Instagram Reel URL format.";
        }
        return null;
    };

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        setError(null);
        setResults(null);

        const validationError = validate();
        if (validationError) {
            setError(validationError);
            return;
        }

        setIsLoading(true);
        try {
            const data = await ingestVideos(youtubeUrl, instagramUrl);
            setResults(data.videos);
        } catch (err: any) {
            setError(err.message || "Failed to analyze videos.");
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="max-w-2xl mx-auto p-6 bg-white rounded-xl shadow-md space-y-6">
            <h2 className="text-2xl font-bold text-gray-800 text-center">Video Comparison RAG</h2>
            <form onSubmit={handleSubmit} className="space-y-4">
                <div>
                    <label className="block text-sm font-medium text-gray-700">YouTube URL</label>
                    <input
                        type="url"
                        value={youtubeUrl}
                        onChange={(e) => setYoutubeUrl(e.target.value)}
                        placeholder="https://youtube.com/watch?v=..."
                        className="mt-1 block w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-blue-500 focus:border-blue-500"
                        disabled={isLoading}
                    />
                </div>
                <div>
                    <label className="block text-sm font-medium text-gray-700">Instagram Reel URL</label>
                    <input
                        type="url"
                        value={instagramUrl}
                        onChange={(e) => setInstagramUrl(e.target.value)}
                        placeholder="https://instagram.com/reel/..."
                        className="mt-1 block w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-blue-500 focus:border-blue-500"
                        disabled={isLoading}
                    />
                </div>

                {error && (
                    <div className="p-3 bg-red-100 border border-red-400 text-red-700 rounded">
                        {error}
                    </div>
                )}

                <button
                    type="submit"
                    disabled={isLoading}
                    className="w-full bg-blue-600 text-white py-2 px-4 rounded hover:bg-blue-700 disabled:opacity-50 transition"
                >
                    {isLoading ? "Analyzing videos..." : "Analyze"}
                </button>
            </form>

            {results && (
                <div className="mt-8">
                    <h3 className="text-lg font-semibold text-gray-800 mb-4">Ingestion Results</h3>
                    <div className="space-y-4">
                        {results.map((video) => (
                            <div key={video.video_id} className="p-4 border rounded bg-gray-50 overflow-auto">
                                <h4 className="font-bold text-md mb-2 capitalize">{video.platform} Metadata</h4>
                                <pre className="text-xs text-gray-700 whitespace-pre-wrap break-all">
                                    {JSON.stringify(video, null, 2)}
                                </pre>
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
}
