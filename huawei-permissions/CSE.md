## CSE

来源：/Users/sailv/IdeaProjects/actions/pdf/CSE.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| cse:engine:get | GET /v2/{project_id}/enginemgr/engines/{engine_id} | cse:engine:get |  |
| cse:engine:update | PUT /v2/{project_id}/enginemgr/engines/{engine_id}/actions | cse:engine:update |  |
| cse:engine:get | GET /v2/{project_id}/enginemgr/engines/{engine_id}/jobs/{job_id} | cse:engine:get |  |
| cse:engine:list | GET /v2/{project_id}/enginemgr/engines | cse:engine:list |  |
| cse:engine:update | POST /v3/{project_id}/accounts/{name}/password | cse:engine:update |  |
| cse:config:download | POST /v1/{project_id}/kie/download | cse:config:download |  |
| cse:config:upload | POST /v1/{project_id}/kie/file | cse:config:upload |  |
| cse:namespace:get | GET /v1/{project_id}/kie/kv | cse:namespace:get |  |
| cse:namespace:update | POST /v1/{project_id}/kie/kv | cse:namespace:update |  |
| cse:namespace:update | DELETE /v1/{project_id}/kie/kv | cse:namespace:update |  |
| cse:namespace:update | PUT /v1/{project_id}/kie/kv/{kv_id} | cse:namespace:update |  |
| cse:namespace:update | DELETE /v1/{project_id}/kie/kv/{kv_id} | cse:namespace:update |  |
| cse:namespace:get | GET /v1/{project_id}/nacos/v1/console/namespaces | cse:namespace:get |  |
| cse:namespace:delete | DELETE /v1/{project_id}/nacos/v1/console/namespaces | cse:namespace:delete |  |
| cse:namespace:create | POST /v1/{project_id}/nacos/v1/console/namespaces | cse:namespace:create |  |
| cse:namespace:update | PUT /v1/{project_id}/nacos/v1/console/namespaces | cse:namespace:update |  |
| cse:engine:tagResource | POST /v2/{project_id}/{resource_type}/{resource_id}/tags/create | cse:engine:tagResource |  |
| cse:engine:create | POST /v2/{project_id}/enginemgr/engines | cse:engine:create |  |
| cse:engine:get | GET /v2/{project_id}/enginemgr/engines/{engine_id} | cse:engine:get |  |
| cse:engine:delete | DELETE /v2/{project_id}/enginemgr/engines/{engine_id} | cse:engine:delete |  |
| cse:engine:resize | PUT /v2/{project_id}/enginemgr/engines/{engine_id}/resize | cse:engine:resize |  |
| cse:engine:update | PUT /v2/{project_id}/enginemgr/engines/{engine_id}/config | cse:engine:update |  |
| cse:engine:upgrade | PUT /v2/{project_id}/enginemgr/engines/{engine_id}/upgrade | cse:engine:upgrade |  |
| cse:engine:update | DELETE /v3/{project_id}/accounts/{name} | cse:engine:update |  |
| cse:engine:modify | PUT /v3/{project_id}/accounts/{name} | cse:engine:modify |  |
| cse:policy:list | GET /v3/{project_id}/govern/governance/{kind} | cse:policy:list |  |
| cse:policy:create | POST /v3/{project_id}/govern/governance/{kind} | cse:policy:create |  |
| cse:policy:delete | DELETE /v3/{project_id}/govern/governance/{kind}/{policy_id} | cse:policy:delete |  |
| cse:policy:get | GET /v3/{project_id}/govern/governance/{kind}/{policy_id} | cse:policy:get |  |
| cse:policy:update | PUT /v3/{project_id}/govern/governance/{kind}/{policy_id} | cse:policy:update |  |
| cse:policy:list | GET /v3/{project_id}/govern/governance/display | cse:policy:list |  |
| cse:policy:delete | DELETE /v3/{project_id}/govern/route-rule/microservices/{service_name} | cse:policy:delete |  |
| cse:policy:update | PUT /v3/{project_id}/govern/route-rule/microservices/{service_name} | cse:policy:update |  |
| cse:policy:get | GET /v3/{project_id}/govern/route-rule/microservices/{service_name} | cse:policy:get |  |
| cse:engine:create | POST /cseengine/v1/engines/{engine_id}/backups/{backup_id}/recovery | cse:engine:create |  |
| cse:engine:create | POST /cseengine/v1/engines/{engineId}/backup-strategies | cse:engine:create |  |
