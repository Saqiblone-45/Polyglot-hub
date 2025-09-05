import { useEffect, useState } from 'react'

export default function LiveFeed() {
  const [items, setItems] = useState([])

  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8000/ws/feed')
    ws.onmessage = (e) => {
      const data = JSON.parse(e.data)
      setItems(prev => [data, ...prev].slice(0, 200))
    }
    return () => ws.close()
  }, [])

  return (
    <div>
      <h2>Live Feed</h2>
      <ul>
        {items.map(item => (
          <li key={item._id}>
            <div><strong>{item.source}</strong> {item.text || item.caption}</div>
            {item.insights?.summary && <p>{item.insights.summary}</p>}
          </li>
        ))}
      </ul>
    </div>
  )
}