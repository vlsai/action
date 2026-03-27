## IMS

来源：/Users/sailv/IdeaProjects/actions/pdf/IMS.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| ims:images:list | GET /v2/cloudimages | ims:images:list |  |
| ims:images:create | POST /v2/images | ims:images:create |  |
| ims:images:copyInRegion | POST /v1/cloudimages/{image_id}/copy | ims:images:copyInRegion | ims:serverImages:create |
| ims:images:copyCrossRegion | POST /v1/cloudimages/{image_id}/cross_region_copy | ims:images:copyCrossRegion |  |
| ims:quotas:get | GET /v1/cloudimages/quota | ims:quotas:get |  |
| ims:images:upload | PUT /v1/cloudimages/{image_id}/upload | ims:images:upload | ims:images:get<br>ims:images:update |
| ims:wholeImages:create | POST /v1/cloudimages/wholeimages/action | ims:wholeImages:create |  |
| ims:images:export | POST /v1/cloudimages/{image_id}/file | ims:images:export | obs:object:GetObject<br>obs:object:PutObject |
| ims:dataImages:create | POST /v1/cloudimages/dataimages/action | ims:dataImages:create |  |
| ims:serverImages:create | POST /v1/cloudimages/ | ims:serverImages:create |  |
| ims:images:setTags | POST /v2/{project_id}/images/{image_id}/tags | ims:images:setTags |  |
| ims:images:getTags | GET /v1/cloudimages/tags | ims:images:getTags |  |
| ims:images:deleteImage | DELETE /v2/images/{image_id} | ims:images:deleteImage |  |
| ims:images:updateImage | PATCH /v2/cloudimages/{image_id} | ims:images:updateImage |  |
| ims:images:listOsVersion | GET /v1/cloudimages/os_version | ims:images:listOsVersion |  |
| ims:images:getJob | GET /v1/cloudimages/job/{job_id} | ims:images:getJob |  |
| ims:images:import | POST /v2/cloudimages/quickimport/action | ims:images:import | ims:dataImages:create<br>ims:serverImages:create |
| ims:images:setOrDeleteTags | POST /v2/{project_id}/images/{image_id}/tags/action | ims:images:setOrDeleteTags | ims:images:setTags<br>ims:images:deleteTags |
| ims:images:updateMemberStatus | PUT /v1/cloudimages/members | ims:images:updateMemberStatus |  |
| ims:images:getMember | GET /v1/{project_id}/cloudimages/{image_id}/members/{member_id} | ims:images:getMember |  |
| ims:images:listMember | GET /v1/{project_id}/cloudimages/{image_id}/members | ims:images:listMember |  |
| ims:images:addMember | POST /v1/cloudimages/members | ims:images:addMember |  |
| ims:images:deleteMember | DELETE /v1/cloudimages/members | ims:images:deleteMember |  |
| ims:cloudServerImages:create | POST /v2.1/cloudimages/action | ims:cloudServerImages:create |  |
| ims:cloudDataImages:create | POST /v2.1/cloudimages/dataimages/action | ims:cloudDataImages:create |  |
| ims:cloudImages:import | POST /v2.1/cloudimages/quickimport/action | ims:cloudImages:import | ims:cloudDataImages:create<br>ims:cloudServerImages:create |
| ims:cloudImages:copyInRegion | POST /v2.1/cloudimages/{image_id}/copy | ims:cloudImages:copyInRegion | ims:cloudServerImages:create |
| ims:cloudImages:export | POST /v2.1/cloudimages/{image_id}/file | ims:cloudImages:export | obs:object:PutObject<br>obs:object:GetObject |
| ims:images:listImagesByTag | POST /v2/{project_id}/images/resource_instances/action | ims:images:listImagesByTag |  |
| ims:images:showImageTags | GET /v2/{project_id}/images/{image_id}/tags | ims:images:showImageTags |  |
| ims:images:listImageTags | GET /v2/{project_id}/images/tags | ims:images:listImageTags |  |
| ims:images:deleteTags | DELETE /v1/{project_id}/cloudimages/{image_id}/tags/delete | ims:images:deleteTags |  |
| ims:images:getImageSchema | GET /v2/schemas/image | ims:images:getImageSchema |  |
| ims:images:getImageSchema | GET /v2/schemas/images | ims:images:getImageSchema |  |
| ims:images:getMemberSchema | GET /v2/schemas/member | ims:images:getMemberSchema |  |
| ims:images:getMemberSchema | GET /v2/schemas/members | ims:images:getMemberSchema |  |
