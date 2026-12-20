
import { useEffect, useState } from 'react'

import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts'

import ReviewInput from './components/ReviewInput'
import './App.css'

function App() {
  const [reviews, setReviews] = useState([])
  const [error, setError] = useState('')

  // AI Assistant states
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState('')
  const [sources, setSources] = useState([])
  const [asking, setAsking] = useState(false)
  const [aiError, setAiError] = useState('')

  // Load previously saved reviews from SQLite
  useEffect(() => {
    async function fetchReviews() {
      try {
        const response = await fetch('http://127.0.0.1:8001/reviews')

        if (!response.ok) {
          throw new Error('Failed to load reviews')
        }

        const data = await response.json()
        setReviews(data)

      } catch (error) {
        setError('Could not load saved reviews.')
      }
    }

    fetchReviews()
  }, [])

  // Calculate dashboard statistics
  const totalReviews = reviews.length

  const positiveReviews = reviews.filter(
    review => review.sentiment.toLowerCase() === 'positive'
  ).length

  const negativeReviews = reviews.filter(
    review => review.sentiment.toLowerCase() === 'negative'
  ).length

  const neutralReviews = reviews.filter(
    review => review.sentiment.toLowerCase() === 'neutral'
  ).length

  // Prepare chart data
  const sentimentData = [
    { name: 'Positive', value: positiveReviews },
    { name: 'Negative', value: negativeReviews },
    { name: 'Neutral', value: neutralReviews }
  ]

  const COLORS = ['#22c55e', '#ef4444', '#eab308']

  // Count complaints
  const complaintCounts = {}

  reviews.forEach(review => {
    review.complaints.forEach(complaint => {
      complaintCounts[complaint] =
        (complaintCounts[complaint] || 0) + 1
    })
  })

  // Submit a new review
  async function addReview(newReview) {
    try {
      setError('')

      const response = await fetch('http://127.0.0.1:8001/reviews', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          review: newReview
        })
      })

      if (!response.ok) {
        throw new Error('Failed to submit review')
      }

      await response.json()

const refreshedResponse = await fetch(
  'http://127.0.0.1:8001/reviews'
)

if (!refreshedResponse.ok) {
  throw new Error('Could not refresh reviews')
}

const updatedReviews = await refreshedResponse.json()
setReviews(updatedReviews)

return true

    } catch (error) {
      setError('Could not connect to the backend. Please try again.')
      return false
    }
  }

  // Ask the AI Customer Intelligence Assistant
  async function askAI(event) {
    event.preventDefault()

    if (!question.trim()) {
      setAiError('Please enter a question.')
      return
    }

    try {
      setAsking(true)
      setAiError('')
      setAnswer('')
      setSources([])

      const response = await fetch('http://127.0.0.1:8001/ask', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          question: question.trim()
        })
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(
          errorData.detail || 'Unable to get an AI response.'
        )
      }

      const data = await response.json()

      setAnswer(data.answer)
      setSources(data.sources || [])

    } catch (error) {
      setAiError(error.message || 'Could not connect to the AI Assistant.')
    } finally {
      setAsking(false)
    }
  }

  return (
    <div>
      <h1>FeedbackIQ</h1>
      <p>Customer Feedback Intelligence</p>

      <ReviewInput onAddReview={addReview} />

      {error && <p>{error}</p>}

      {/* AI Customer Intelligence Assistant */}
      <section className="ai-assistant">
        <h2>AI Customer Intelligence Assistant</h2>

        <p>
          Ask questions about your customer reviews and discover
          useful business insights.
        </p>

        <form onSubmit={askAI}>
          <textarea
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Example: What problems are customers facing with product quality?"
            rows="3"
            disabled={asking}
          />

          <button type="submit" disabled={asking}>
            {asking ? 'Analysing reviews...' : 'Ask AI'}
          </button>
        </form>

        {aiError && (
          <p className="ai-error">{aiError}</p>
        )}

        {asking && (
          <p>Searching customer reviews and generating an answer...</p>
        )}

        {answer && (
          <div className="ai-answer">
            <h3>AI Answer</h3>
            <p>{answer}</p>

            <h3>Supporting Customer Reviews</h3>

            {sources.length > 0 ? (
              sources.map((source) => (
                <div
                  className="source-card"
                  key={source.review_id}
                >
                  <strong>Review #{source.review_id}</strong>

                  <p>{source.review}</p>

                  <small>
                    Similarity: {source.similarity}
                  </small>
                </div>
              ))
            ) : (
              <p>No supporting reviews found.</p>
            )}
          </div>
        )}
      </section>

      {/* Dashboard statistics */}
      <div className="dashboard">

        <div className="stat-card">
          <h3>Total Reviews</h3>
          <p>{totalReviews}</p>
        </div>

        <div className="stat-card">
          <h3>Positive</h3>
          <p>{positiveReviews}</p>
        </div>

        <div className="stat-card">
          <h3>Negative</h3>
          <p>{negativeReviews}</p>
        </div>

        <div className="stat-card">
          <h3>Neutral</h3>
          <p>{neutralReviews}</p>
        </div>

      </div>

      {/* Sentiment chart */}
      <h2>Sentiment Distribution</h2>

      <div className="chart-container">
        <ResponsiveContainer width="100%" height={300}>
          <PieChart>
            <Pie
              data={sentimentData}
              dataKey="value"
              nameKey="name"
              cx="50%"
              cy="50%"
              outerRadius={100}
              label
            >
              {sentimentData.map((entry, index) => (
                <Cell
                  key={entry.name}
                  fill={COLORS[index]}
                />
              ))}
            </Pie>

            <Tooltip />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </div>

      {/* Complaint analytics */}
      <h2>Complaint Analytics</h2>

      {Object.keys(complaintCounts).length > 0 ? (
        <ul>
          {Object.entries(complaintCounts).map(([complaint, count]) => (
            <li key={complaint}>
              {complaint}: {count}
            </li>
          ))}
        </ul>
      ) : (
        <p>No complaints detected yet.</p>
      )}

      {/* Saved customer reviews */}
      <h2>Analysed Customer Reviews</h2>

      {reviews.length > 0 ? (
        reviews.map((review, index) => (
          <div key={review.id ?? index}>

            <p>
              <strong>Review:</strong> {review.review}
            </p>

            <p>
              <strong>Date & Time:</strong>{' '}
              {review.created_at
                ? new Date(review.created_at.replace(' ', 'T') + 'Z').toLocaleString()
                : 'Not available'}
            </p>

            <p>
              <strong>Sentiment:</strong> {review.sentiment}
            </p>

            <p>
              <strong>Confidence:</strong>{' '}
              {(review.confidence * 100).toFixed(2)}%
            </p>

            <p>
              <strong>Detected Complaints:</strong>
            </p>

            {review.complaints.length > 0 ? (
              <ul>
                {review.complaints.map((complaint, i) => (
                  <li key={i}>{complaint}</li>
                ))}
              </ul>
            ) : (
              <p>No complaints detected.</p>
            )}

            <p>
              <strong>Business Improvement Recommendations:</strong>
            </p>

            {review.recommendations.length > 0 ? (
              <ul>
                {review.recommendations.map((recommendation, i) => (
                  <li key={i}>{recommendation}</li>
                ))}
              </ul>
            ) : (
              <p>No recommendations available.</p>
            )}

            <hr />

          </div>
        ))
      ) : (
        <p>No customer reviews available yet.</p>
      )}

    </div>
  )
}

export default App

