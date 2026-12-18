
import { useState } from 'react'

function ReviewInput({ onAddReview }) {
  const [review, setReview] = useState('')

  function handleSubmit(event) {
    event.preventDefault()

    if (review.trim() === '') return

    onAddReview(review)
    setReview('')
  }

  return (
    <form onSubmit={handleSubmit}>
      <h2>Enter Customer Review</h2>

      <textarea
        placeholder="Write your customer feedback here..."
        value={review}
        onChange={(event) => setReview(event.target.value)}
      />

      <button type="submit">
        Submit Review
      </button>
    </form>
  )
}

export default ReviewInput
