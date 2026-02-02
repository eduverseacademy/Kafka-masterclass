from kafka import KafkaConsumer 
 
consumer = KafkaConsumer( 
    "orders", 
    bootstrap_servers="host.docker.internal:29092", 
    group_id="orders_consume_manualoffset",
    enable_auto_commit=False, 
    auto_offset_reset="earliest" 
) 
 
for msg in consumer: 
    print("Processing:", msg.value) 
    # simulate successful processing 
    consumer.commit() 
    print("Offset committed")