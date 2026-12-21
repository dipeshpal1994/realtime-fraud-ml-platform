"use client";

import { FormEvent, useState } from "react";

const sample = `{"transaction_id":"tx-42","account_id":"acct-7","amount":4200,"country":"ZZ","device_age_days":0,"velocity_1h":8}`;

export default function Home() {
  const [payload, setPayload] = useState(sample);
  const [result, setResult] = useState("Run a request to inspect the response.");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000"}/v1/transactions/score`, {
        method: "POST",
        headers: { "content-type": "application/json", "x-api-key": "local-development-key" },
        body: payload,
      });
      const body = await response.json();
      setResult(JSON.stringify(body, null, 2));
    } catch (error) {
      setResult(JSON.stringify({ error: String(error) }, null, 2));
    } finally { setLoading(false); }
  }

  return <main>
    <header><span className="badge">AI PORTFOLIO</span><h1>Real-Time Fraud Detection and MLOps Platform</h1><p>Streaming feature computation, low-latency scoring, explainability, feedback, drift monitoring, and model promotion.</p></header>
    <section className="grid">
      <form className="card" onSubmit={submit}>
        <h2>API Workbench</h2><label htmlFor="payload">JSON request</label>
        <textarea id="payload" value={payload} onChange={event => setPayload(event.target.value)} rows={15} />
        <button disabled={loading}>{loading ? "Running…" : "Score Transaction"}</button>
      </form>
      <article className="card"><h2>Result</h2><pre>{result}</pre></article>
    </section>
    <section className="card architecture"><h2>Production design</h2><p>FastAPI, Next.js, streaming, feature engineering, model serving, explainability, feedback loops, MLflow, drift and SLOs.</p><p><strong>AWS:</strong> MSK or Kinesis, ECS/EKS, SageMaker, Feature Store, DynamoDB, S3, Glue, Athena, CloudWatch.</p><p><strong>Azure:</strong> Event Hubs, AKS/Container Apps, Azure ML, Cosmos DB, ADLS, Synapse, Azure Monitor.</p></section>
  </main>;
}
