## SFS_Turbo

来源：/Users/sailv/IdeaProjects/actions/pdf/SFS_Turbo.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| sfsturbo:shares:createShare | POST /v1/{project_id}/sfs-turbo/shares | sfsturbo:shares:createShare | billing:order:pay<br>billing:contract:viewDiscount<br>vpc:vpcs:get<br>vpc:subnets:get<br>vpc:securityGroups:get<br>vpc:securityGroups:create<br>vpc:ports:get<br>vpc:ports:create<br>vpc:ports:update<br>vpc:securityGroupRules:get<br>vpc:securityGroupRules:create<br>vpc:quotas:list<br>cbr:backups:get<br>cbr:vaults:addResources<br>cbr:vaults:create<br>evs:types:get<br>kms:cmk:listGrants<br>kms:cmk:createGrant<br>kms:cmk:get<br>sfsturbo:shares:getAZInfo<br>sfsturbo:shares:getQuota<br>sfsturbo:shares:getFlavors<br>sfsturbo:shares:checkShareName<br>eps:enterpriseProjects:list |
| sfsturbo:shares:getAllShares | GET /v1/{project_id}/sfs-turbo/shares/detail | sfsturbo:shares:getAllShares |  |
| sfsturbo:shares:getShare | GET /v1/{project_id}/sfs-turbo/shares/{share_id} | sfsturbo:shares:getShare |  |
| sfsturbo:shares:deleteShare | DELETE /v1/{project_id}/sfs-turbo/shares/{share_id} | sfsturbo:shares:deleteShare | vpc:ports:get<br>vpc:ports:delete<br>vpc:securityGroupRules:delete<br>vpc:securityGroups:delete |
| sfsturbo:shares:extendShare | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/action | sfsturbo:shares:extendShare | billing:order:pay<br>vpc:vpcs:get<br>vpc:subnets:get<br>vpc:ports:get<br>vpc:ports:create<br>vpc:ports:update |
| sfsturbo:shares:updateShareSecurityGroup | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/action | sfsturbo:shares:updateShareSecurityGroup | vpc:ports:update<br>vpc:securityGroups:get<br>vpc:securityGroupRules:create<br>vpc:securityGroupRules:delete<br>vpc:subnets:get<br>vpc:vpcs:get |
| sfsturbo:shares:addTag | POST /v1/{project_id}/sfs-turbo/{share_id}/tags | sfsturbo:shares:addTag |  |
| sfsturbo:shares:getTag | GET /v1/{project_id}/sfs-turbo/{share_id}/tags | sfsturbo:shares:getTag |  |
| sfsturbo:shares:deleteTag | DELETE /v1/{project_id}/sfs-turbo/{share_id}/tags/{key} | sfsturbo:shares:deleteTag |  |
| sfsturbo:shares:batchResTag | POST /v1/{project_id}/sfs-turbo/{share_id}/tags/action | sfsturbo:shares:batchResTag |  |
| sfsturbo:shares:getAllTag | POST /v1/{project_id}/sfs-turbo/resource_instances/action | sfsturbo:shares:getAllTag |  |
| sfsturbo:shares:renameShare | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/action | sfsturbo:shares:renameShare |  |
| sfsturbo:shares:createFsAsyncTask | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/{feature}/tasks | sfsturbo:shares:createFsAsyncTask |  |
| sfsturbo:shares:listFsAsyncTasks | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/{feature}/tasks | sfsturbo:shares:listFsAsyncTasks |  |
| sfsturbo:shares:showFsAsyncTask | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/{feature}/tasks/{task_id} | sfsturbo:shares:showFsAsyncTask |  |
| sfsturbo:shares:deleteFsAsyncTask | DELETE /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/{feature}/tasks/{task_id} | sfsturbo:shares:deleteFsAsyncTask |  |
| sfsturbo:shares:addDataRepository | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/action | sfsturbo:shares:addDataRepository |  |
| sfsturbo:shares:createBackendTarget | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/targets | sfsturbo:shares:createBackendTarget | obs:bucket:putBucketPolicy<br>vpc:ports:get<br>vpc:ports:create<br>vpc:subnets:get |
| sfsturbo:shares:listBackendTargets | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/targets | sfsturbo:shares:listBackendTargets |  |
| sfsturbo:shares:showBackendTargetInfo | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/targets/{target_id} | sfsturbo:shares:showBackendTargetInfo |  |
| sfsturbo:shares:deleteBackendTarget | DELETE /v1/{project_id}/sfs-turbo/shares/{share_id}/targets/{target_id} | sfsturbo:shares:deleteBackendTarget |  |
| sfsturbo:shares:createDataRepositoryTask | POST /v1/{project_id}/sfs-turbo/{share_id}/hpc-cache/task | sfsturbo:shares:createDataRepositoryTask | obs:bucket:headBucket |
| sfsturbo:shares:getDataRepositoryTask | GET /v1/{project_id}/sfs-turbo/{share_id}/hpc-cache/task/{task_id} | sfsturbo:shares:getDataRepositoryTask |  |
| sfsturbo:shares:getAllDataRepositoryTasks | GET /v1/{project_id}/sfs-turbo/{share_id}/hpc-cache/tasks | sfsturbo:shares:getAllDataRepositoryTasks |  |
| sfsturbo:shares:updateHpcShare | PUT /v1/{project_id}/sfs-turbo/shares/{share_id} | sfsturbo:shares:updateHpcShare |  |
| sfsturbo:shares:createFsDirQuota | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/dir-quota | sfsturbo:shares:createFsDirQuota |  |
| sfsturbo:shares:updateFsDirQuota | PUT /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/dir-quota | sfsturbo:shares:updateFsDirQuota |  |
| sfsturbo:shares:showFsDirQuota | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/dir-quota | sfsturbo:shares:showFsDirQuota |  |
| sfsturbo:shares:deleteFsDirQuota | DELETE /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/dir-quota | sfsturbo:shares:deleteFsDirQuota |  |
| sfsturbo:shares:createFsDir | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/dir | sfsturbo:shares:createFsDir |  |
| sfsturbo:shares:showFsDir | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/dir | sfsturbo:shares:showFsDir |  |
| sfsturbo:shares:deleteFsDir | DELETE /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/dir | sfsturbo:shares:deleteFsDir |  |
| sfsturbo:shares:showFsDirUsage | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/dir-usage | sfsturbo:shares:showFsDirUsage |  |
| sfsturbo:shares:createPermRule | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/perm-rules | sfsturbo:shares:createPermRule |  |
| sfsturbo:shares:listPermRules | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/perm-rules | sfsturbo:shares:listPermRules |  |
| sfsturbo:shares:showPermRule | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/perm-rules/{rule_id} | sfsturbo:shares:showPermRule |  |
| sfsturbo:shares:updatePermRule | PUT /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/perm-rules/{rule_id} | sfsturbo:shares:updatePermRule |  |
| sfsturbo:shares:deletePermRule | DELETE /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/perm-rules/{rule_id} | sfsturbo:shares:deletePermRule |  |
| sfsturbo:shares:createLdap | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/ldap | sfsturbo:shares:createLdap |  |
| sfsturbo:shares:showLdap | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/ldap | sfsturbo:shares:showLdap |  |
| sfsturbo:shares:updateLdap | PUT /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/ldap | sfsturbo:shares:updateLdap |  |
| sfsturbo:shares:deleteLdap | DELETE /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/ldap | sfsturbo:shares:deleteLdap |  |
| sfsturbo:shares:getJob | GET /v1/{project_id}/sfs-turbo/jobs/{job_id} | sfsturbo:shares:getJob |  |
| sfsturbo:shares:showClientIpInfo | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/action | sfsturbo:shares:showClientIpInfo |  |
| sfsturbo:shares:deleteDataRepositoryTask | DELETE /v1/{project_id}/sfs-turbo/{share_id}/hpc-cache/task/{task_id} | sfsturbo:shares:deleteDataRepositoryTask |  |
| sfsturbo:shares:updateObsTargetPolicy | PUT /v1/{project_id}/sfs-turbo/shares/{share_id}/targets/{target_id}/policy | sfsturbo:shares:updateObsTargetPolicy |  |
| sfsturbo:shares:updateObsTargetAttributes | PUT /v1/{project_id}/sfs-turbo/shares/{share_id}/targets/{target_id}/attributes | sfsturbo:shares:updateObsTargetAttributes |  |
| sfsturbo:shares:addActiveDirectoryDomain | POST /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/active-directory-domain | sfsturbo:shares:addActiveDirectoryDomain |  |
| sfsturbo:shares:deleteActiveDirectoryDomain | DELETE /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/active-directory-domain | sfsturbo:shares:deleteActiveDirectoryDomain |  |
| sfsturbo:shares:showActiveDirectoryDomain | GET /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/active-directory-domain | sfsturbo:shares:showActiveDirectoryDomain |  |
| sfsturbo:shares:updateActiveDirectoryDomain | PUT /v1/{project_id}/sfs-turbo/shares/{share_id}/fs/active-directory-domain | sfsturbo:shares:updateActiveDirectoryDomain |  |
| sfsturbo:shares:changeChargeMode | POST /v2/{project_id}/sfs-turbo/shares/{share_id}/change-charge-mode | sfsturbo:shares:changeChargeMode |  |
| sfsturbo:shares:getFlavors | GET /v1/{project_id}/sfs-turbo/share-types | sfsturbo:shares:getFlavors |  |
