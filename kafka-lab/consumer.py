from kafka import KafkaConsumer 
 
consumer = KafkaConsumer( 
    "orders", 
    bootstrap_servers=" host.docker.internal:29092", 
    group_id= "cosume_orders",
    auto_offset_reset="earliest",
    enable_auto_commit=True
) 

for msg in consumer: 
    print(msg.value)