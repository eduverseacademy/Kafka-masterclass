from kafka import KafkaProducer 

producer = KafkaProducer( 
    bootstrap_servers="host.docker.internal:29092", 
    acks="all", 
    retries=5, 
    enable_idempotence=True, 
    transactional_id="my-transactional-producer" 
) 
 
# REQUIRED 
producer.init_transactions() 

try: 
    producer.begin_transaction() 
    producer.send("orders", b"order-101") 
    producer.commit_transaction() 

except Exception as e: 
    producer.abort_transaction() 
    print("Transaction aborted:", e) 

producer.close() 
  

print("Message sent with exactly-once semantics") 