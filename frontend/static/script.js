function checkFraud() {
     fetch('/predict', {
         method: 'POST',
         headers: {
             'Content-Type': 'application/json'
         },
         body: JSON.stringify({
             amount: document.getElementById('amount').value,
             atm_distance: document.getElementById('distance').value,
             daily_txn_count: document.getElementById('count').value,
             foreign_txn: document.getElementById('foreign').value,
             model: document.getElementById('model').value
         })
     })
     .then(res => res.json())
     .then(data => {
         document.getElementById('result').innerText = data.result;
     });
 }
 