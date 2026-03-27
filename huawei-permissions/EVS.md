## EVS

来源：/Users/sailv/IdeaProjects/actions/pdf/EVS.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| evs:volumes:create | POST /v2.1/{project_id}/cloudvolumes | evs:volumes:create | billing:order:pay |
| evs:volumes:revert | POST /v3/{project_id}/recycle-bin-volumes/{volume_id}/revert | evs:volumes:revert |  |
| evs:volumes:list | GET /v3/{project_id}/recycle-bin-volumes/detail | evs:volumes:list |  |
| evs:volumes:get | GET /v3/{project_id}/recycle-bin-volumes/{volume_id} | evs:volumes:get |  |
| evs:volumes:delete | DELETE /v3/{project_id}/recycle-bin-volumes/{volume_id} | evs:volumes:delete |  |
| evs:recycle_policy:get | GET /v3/{project_id}/recycle-bin-volumes/policy | evs:recycle_policy:get |  |
| evs:recycle_policy:update | PUT /v3/{project_id}/recycle-bin-volumes/policy | evs:recycle_policy:update |  |
| evs:volumes:create | POST /v2/{project_id}/cloudvolumes | evs:volumes:create |  |
| evs:volumes:create | POST /v3/{project_id}/cloudvolumes | evs:volumes:create |  |
| evs:volumes:list | GET /v2/{project_id}/cloudvolumes/detail | evs:volumes:list |  |
| evs:volumes:get | GET /v2/{project_id}/cloudvolumes/{volume_id} | evs:volumes:get |  |
| evs:volumes:delete | DELETE /v2/{project_id}/cloudvolumes/{volume_id} | evs:volumes:delete |  |
| evs:volumes:update | PUT /v2/{project_id}/cloudvolumes/{volume_id} | evs:volumes:update |  |
| evs:volumes:resize | POST /v2.1/{project_id}/cloudvolumes/{volume_id}/action | evs:volumes:resize | billing:order:pay<br>evs:volumes:resizebilling:order:pay |
| evs:volumes:resize | POST /v2/{project_id}/cloudvolumes/{volume_id}/action | evs:volumes:resize |  |
| evs:volumes:modifyQos | PUT /v5/{project_id}/cloudvolumes/{volume_id}/qos | evs:volumes:modifyQos |  |
| evs:volumes:retype | POST /v2/{project_id}/volumes/{volume_id}/retype | evs:volumes:retype | billing:order:pay |
| evs:volumes:delete | POST /v2/{project_id}/cloudvolumes/unsubscribe | evs:volumes:delete | billing:subscription:unsubscribe |
| evs:snapshots:create | POST /v2/{project_id}/cloudsnapshots | evs:snapshots:create |  |
| evs:snapshots:list | GET /v2/{project_id}/cloudsnapshots/detail | evs:snapshots:list |  |
| evs:snapshots:get | GET /v2/{project_id}/cloudsnapshots/{snapshot_id} | evs:snapshots:get |  |
| evs:snapshots:delete | DELETE /v2/{project_id}/cloudsnapshots/{snapshot_id} | evs:snapshots:delete |  |
| evs:snapshots:update | PUT /v2/{project_id}/cloudsnapshots/{snapshot_id} | evs:snapshots:update |  |
| evs:snapshots:rollback | POST /v2/{project_id}/cloudsnapshots/{snapshot_id}/rollback | evs:snapshots:rollback |  |
| evs:volumes:tagResource | POST /v2/{project_id}/cloudvolumes/{volume_id}/tags/action | evs:volumes:tagResource |  |
| evs:volumes:unTagResource | POST /v2/{project_id}/cloudvolumes/{volume_id}/tags/action | evs:volumes:unTagResource |  |
| evs:volumes:listTags | GET /v2/{project_id}/cloudvolumes/tags | evs:volumes:listTags |  |
| evs:volumes:listTagsForResource | GET /v2/{project_id}/cloudvolumes/{volume_id}/tags | evs:volumes:listTagsForResource |  |
| evs:volumes:listResourcesByTag | POST /v2/{project_id}/cloudvolumes/resource_instances/action | evs:volumes:listResourcesByTag |  |
