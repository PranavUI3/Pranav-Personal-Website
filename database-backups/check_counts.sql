SELECT 'Conversation' AS table_name, COUNT(*) FROM public."Conversation"
UNION ALL
SELECT 'Message', COUNT(*) FROM public."Message"
UNION ALL
SELECT 'RAG chunks', COUNT(*) FROM rag.knowledge_chunks;