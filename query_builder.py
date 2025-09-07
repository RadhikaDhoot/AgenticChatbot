import re
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
def build_query(user_input: str) -> str:
    logger.info(f"Received user input: {user_input}")

# Application lookup
    if all(word in user_input for word in ["risk", "application"]):
        parts = user_input.split("application", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:IDM_Artifact) where a.nativeId IN $nativeId RETURN a.`Risk Level`"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}

    elif all(word in user_input for word in ["owner", "application"]):
        parts = user_input.split("application", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:IDM_Artifact) where a.nativeId IN $nativeId RETURN a.Owner"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["native status", "application"]):
        parts = user_input.split("application", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:IDM_Artifact) where a.nativeId IN $nativeId RETURN a.nativeStatus"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}

    elif all(word in user_input for word in ["type", "application"]):
        parts = user_input.split("application", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:IDM_Artifact) where a.nativeId IN $nativeId RETURN a.applicationType"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["update time", "application"]):
        parts = user_input.split("application", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:IDM_Artifact) where a.nativeId IN $nativeId RETURN a.updateTime"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["create time", "application"]):
        parts = user_input.split("application", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:IDM_Artifact) where a.nativeId IN $nativeId RETURN a.createTime"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}

    
    # Account lookup
    elif all(word in user_input for word in ["status", "account"]):
        parts = user_input.split("account", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:Account) where a.nativeId IN $nativeId RETURN a.nativeStatus"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["update time", "account"]):
        parts = user_input.split("account", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:Account) where a.nativeId IN $nativeId RETURN a.updateTime"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["create time", "account"]):
        parts = user_input.split("account", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:Account) where a.nativeId IN $nativeId RETURN a.createTime"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    # Entitlement lookup
    elif all(word in user_input for word in ["applicationType", "entitlement"]):
        parts = user_input.split("entitlement", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (e:Entitlement) where e.nativeId IN $nativeId RETURN e.applicationType"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["update time", "entitlement"]):
        parts = user_input.split("entitlement", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (e:Entitlement) where e.nativeId IN $nativeId RETURN e.updateTime"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["create time", "entitlement"]):
        parts = user_input.split("entitlement", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (e:Entitlement) where e.nativeId IN $nativeId RETURN e.createTime"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["type", "entitlement"]):
        parts = user_input.split("entitlement", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (e:Entitlement) where e.nativeId IN $nativeId RETURN e.nativeType"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif all(word in user_input for word in ["app id", "entitlement"]):
        parts = user_input.split("entitlement", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (e:Entitlement) where e.nativeId IN $nativeId RETURN e.appId"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    elif "entitlement" in user_input:
        parts = user_input.split("entitlement", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (e:Entitlement) WHERE e.nativeId IN $nativeId RETURN e"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}

    elif "account" in user_input:
        parts = user_input.split("account", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else "default_app_id"
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:Account) WHERE a.nativeId IN $nativeId RETURN a"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    # users having high risk entitlements
    
    
    elif any(word in user_input for word in ["application", "app", "artifact"]):
        parts = user_input.split("application", 1)
        ids_str = parts[1].strip() if len(parts) > 1 else ""
        nativeIds = [x.strip() for x in ids_str.split(",") if x.strip()]
        logger.info(f"Extracted nativeIds: {nativeIds}")
        query = "MATCH (a:IDM_Artifact) WHERE a.nativeId IN $nativeIds RETURN a"
        logger.info(f"Executing query: {query} with params: {nativeIds}")
        return query, {"nativeId": nativeIds}
    
    # Last Assessment of certain security control
    elif all(word in user_input for word in ["last", "assessment"]):
        parts = user_input.split("control", 1)
        controlId = parts[1].strip() if len(parts) > 1 else "default_app_id"
        logger.info(f"Extracted nativeIds: {controlId}")
        query = """
        MATCH (task:`Assessment Task`) 
        WHERE task.`Control Id` = $controlId
        AND task.nativeStatus = 'Completed'
        RETURN task.nativeStatus AS NativeStatus, 
               apoc.convert.fromJsonMap(task.data)['Completed On'] AS CompletedOn
        """
        logger.info(f"Executing query: {query} with params: {controlId}")
        return query, {"controlId": controlId}

    # Default query if nothing matches
    return "MATCH (n) RETURN n LIMIT 1"
