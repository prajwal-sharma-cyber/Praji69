import json
_counter={"visits":0}
def lambda_handler(event, context=None):
    path=(event or {}).get("rawPath","/api/visits")
    if path.endswith("/visits"):
        _counter["visits"]+=1
        body={"visits":_counter["visits"],"owner":"Prajwal Sharma","service":"serverless-resume-api"}
        return {"statusCode":200,"headers":{"Content-Type":"application/json","Access-Control-Allow-Origin":"*"},"body":json.dumps(body)}
    return {"statusCode":404,"body":json.dumps({"error":"not found"})}
if __name__=="__main__":
    print(lambda_handler({"rawPath":"/api/visits"}))
