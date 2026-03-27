## OBS

来源：/Users/sailv/IdeaProjects/actions/pdf/OBS.pdf

| 权限 | API | Action | 依赖Action |
| --- | --- | --- | --- |
| obs:bucket:putReplicationConfiguration | PUT /?replication | obs:bucket:putReplicationConfiguration |  |
| obs:bucket:getReplicationConfiguration | GET /?replication | obs:bucket:getReplicationConfiguration |  |
| obs:bucket:deleteReplicationConfiguration | DELETE /?replication | obs:bucket:deleteReplicationConfiguration |  |
| obs:object:putObjectAcl | PUT /ObjectName?acl | obs:object:putObjectAcl |  |
| obs:object:putObjectVersionAcl | PUT /ObjectName?acl | obs:object:putObjectVersionAcl |  |
| obs:object:getObjectAcl | GET /ObjectName?acl | obs:object:getObjectAcl |  |
| obs:object:getObjectVersionAcl | GET /ObjectName?acl | obs:object:getObjectVersionAcl |  |
| obs:object:modifyObjectMetadata | PUT /ObjectName?metadata | obs:object:modifyObjectMetadata |  |
| obs:object:putObject | POST / | obs:object:putObject | kms:cmk:create<br>kms:cmk:list<br>kms:cmk:createDataKey<br>functiongraph:function:invokeAsync<br>functiongraph:workflow:invoke<br>smn:topic:publish |
| obs:object:putObject | PUT /ObjectName | obs:object:putObject | kms:cmk:create<br>kms:cmk:list<br>kms:cmk:createDataKey<br>functiongraph:function:invokeAsync<br>functiongraph:workflow:invoke<br>smn:topic:publish |
| obs:object:putObjectTagging | PUT /objectname?tagging&versionId=versionid | obs:object:putObjectTagging | obs:object:putObjectVersionTagging |
| obs:object:putObjectTagging | PUT /objectName?tagging | obs:object:putObjectTagging |  |
| obs:object:getObject | GET /ObjectName | obs:object:getObject | kms:cmk:create<br>kms:cmk:list<br>kms:cmk:decryptDataKey |
| obs:object:getObjectTagging | GET /objectname?tagging&versionId=versionid | obs:object:getObjectTagging | obs:object:getObjectVersionTagging |
| obs:object:getObjectTagging | GET /objectName?tagging | obs:object:getObjectTagging |  |
| obs:object:getObjectVersion | GET /ObjectName | obs:object:getObjectVersion | kms:cmk:create<br>kms:cmk:list<br>kms:cmk:decryptDataKey |
| obs:object:getObject | HEAD /ObjectName | obs:object:getObject | obs:object:getObjectRetention |
| obs:object:getObjectVersion | HEAD /ObjectName | obs:object:getObjectVersion | obs:object:getObjectRetention |
| obs:object:deleteObject | DELETE /ObjectName | obs:object:deleteObject | functiongraph:function:invokeAsync<br>functiongraph:workflow:invoke<br>smn:topic:publish |
| obs:object:deleteObjectTagging | DELETE /objectname?tagging&versionId=versionid | obs:object:deleteObjectTagging | obs:object:deleteObjectVersionTagging |
| obs:object:deleteObjectTagging | DELETE /objectName?tagging | obs:object:deleteObjectTagging |  |
| obs:object:deleteObjectVersion | DELETE /ObjectName | obs:object:deleteObjectVersion | functiongraph:function:invokeAsync<br>functiongraph:workflow:invoke<br>smn:topic:publish |
| obs:object:putObject | POST /ObjectName?uploads | obs:object:putObject | kms:cmk:create<br>kms:cmk:list<br>kms:cmk:createDataKey |
| obs:bucket:listBucketMultipartUploads | GET /?uploads&max-uploads=max | obs:bucket:listBucketMultipartUploads |  |
| obs:object:putObject | PUT /ObjectName?partNumber=partNum&uploadId=uploadID | obs:object:putObject | kms:cmk:createDataKey<br>kms:cmk:decryptDataKey |
| obs:object:listMultipartUploadParts | GET /ObjectName?uploadId=uploadid&max-parts=max&part-number-marker=marker | obs:object:listMultipartUploadParts |  |
| obs:object:abortMultipartUpload | DELETE /ObjectName?uploadId=uploadID | obs:object:abortMultipartUpload |  |
| obs:object:putObject | POST /ObjectName?uploadId=uploadID | obs:object:putObject | functiongraph:function:invokeAsync<br>functiongraph:workflow:invoke<br>smn:topic:publish |
| obs:bucket:putBucketWebsite | PUT /?website | obs:bucket:putBucketWebsite |  |
| obs:bucket:getBucketWebsite | GET /?website | obs:bucket:getBucketWebsite |  |
| obs:bucket:deleteBucketWebsite | DELETE /?website | obs:bucket:deleteBucketWebsite |  |
| obs:bucket:putBucketCORS | PUT /?cors | obs:bucket:putBucketCORS |  |
| obs:bucket:getBucketCORS | GET /?cors | obs:bucket:getBucketCORS |  |
| obs:bucket:putBucketCORS | DELETE /?cors | obs:bucket:putBucketCORS |  |
| obs:bucket:putDirectColdAccessConfiguration | PUT /?directcoldaccess | obs:bucket:putDirectColdAccessConfiguration |  |
| obs:bucket:getDirectColdAccessConfiguration | GET /?directcoldaccess | obs:bucket:getDirectColdAccessConfiguration |  |
| obs:bucket:deleteDirectColdAccessConfiguration | DELETE /?directcoldaccess | obs:bucket:deleteDirectColdAccessConfiguration |  |
| obs:object:restoreObject | POST /ObjectName?restore&versionId=VersionID | obs:object:restoreObject |  |
| obs:bucket:putBucketQuota | PUT /?quota | obs:bucket:putBucketQuota |  |
| obs:bucket:getBucketQuota | GET /?quota | obs:bucket:getBucketQuota |  |
| obs:bucket:putLifecycleConfiguration | PUT /?lifecycle | obs:bucket:putLifecycleConfiguration |  |
| obs:bucket:putLifecycleConfiguration | DELETE /?lifecycle | obs:bucket:putLifecycleConfiguration |  |
| obs:bucket:getLifecycleConfiguration | GET /?lifecycle | obs:bucket:getLifecycleConfiguration |  |
| obs:bucket:putBucketAcl | PUT /?acl | obs:bucket:putBucketAcl |  |
| obs:bucket:getBucketAcl | GET /?acl | obs:bucket:getBucketAcl |  |
| obs:bucket:putBucketLogging | PUT /?logging | obs:bucket:putBucketLogging |  |
| obs:bucket:getBucketLogging | GET /?logging | obs:bucket:getBucketLogging |  |
| obs:bucket:putBucketTagging | PUT /?tagging | obs:bucket:putBucketTagging |  |
| obs:bucket:getBucketTagging | GET /?tagging | obs:bucket:getBucketTagging |  |
| obs:bucket:deleteBucketTagging | DELETE /?tagging | obs:bucket:deleteBucketTagging |  |
| obs:bucket:putBucketPolicy | PUT /?policy | obs:bucket:putBucketPolicy |  |
| obs:bucket:getBucketPolicy | GET /?policy | obs:bucket:getBucketPolicy |  |
| obs:bucket:deleteBucketPolicy | DELETE /?policy | obs:bucket:deleteBucketPolicy |  |
| obs:bucket:getBucketStorage | GET /?storageinfo | obs:bucket:getBucketStorage |  |
| obs:bucket:createBucket | PUT / | obs:bucket:createBucket |  |
| obs:bucket:deleteBucket | DELETE / | obs:bucket:deleteBucket |  |
| obs:bucket:headBucket | HEAD / | obs:bucket:headBucket |  |
| obs:bucket:listBucket | GET / | obs:bucket:listBucket |  |
| obs:bucket:getBucketLocation | GET /?location | obs:bucket:getBucketLocation |  |
| obs:bucket:putBucketVersioning | PUT /?versioning | obs:bucket:putBucketVersioning |  |
| obs:bucket:getBucketVersioning | GET /?versioning | obs:bucket:getBucketVersioning |  |
| obs:bucket:listBucketVersions | GET /?versions | obs:bucket:listBucketVersions |  |
| obs:bucket:putEncryptionConfiguration | PUT /?encryption | obs:bucket:putEncryptionConfiguration | kms:cmk:get |
| obs:bucket:getEncryptionConfiguration | GET /?encryption | obs:bucket:getEncryptionConfiguration |  |
| obs:bucket:putEncryptionConfiguration | DELETE /?encryption | obs:bucket:putEncryptionConfiguration |  |
| obs:bucket:putBucketInventoryConfiguration | PUT /?inventory&id=configuration-id | obs:bucket:putBucketInventoryConfiguration |  |
| obs:bucket:getBucketInventoryConfiguration | GET /?inventory&id=configuration-id | obs:bucket:getBucketInventoryConfiguration |  |
| obs:bucket:getBucketInventoryConfiguration | GET /?inventory | obs:bucket:getBucketInventoryConfiguration |  |
| obs:bucket:deleteBucketInventoryConfiguration | DELETE /?inventory&id=configuration-id | obs:bucket:deleteBucketInventoryConfiguration |  |
| obs:bucket:putBucketStoragePolicy | PUT /?storageClass | obs:bucket:putBucketStoragePolicy |  |
| obs:bucket:getBucketStoragePolicy | GET /?storageClass | obs:bucket:getBucketStoragePolicy |  |
| obs:bucket:putBucketCustomDomainConfiguration | PUT /?customdomain=domainname | obs:bucket:putBucketCustomDomainConfiguration |  |
| obs:bucket:getBucketCustomDomainConfiguration | GET /?customdomain | obs:bucket:getBucketCustomDomainConfiguration |  |
| obs:bucket:deleteBucketCustomDomainConfiguration | DELETE /?customdomain=domainname | obs:bucket:deleteBucketCustomDomainConfiguration |  |
| obs:bucket:putBucketObjectLockConfiguration | PUT /?object-lock | obs:bucket:putBucketObjectLockConfiguration |  |
| obs:bucket:getBucketObjectLockConfiguration | GET /?object-lock | obs:bucket:getBucketObjectLockConfiguration |  |
| obs:object:putObjectRetention | PUT /ObjectName?retention&versionId=versionid | obs:object:putObjectRetention |  |
| obs:object:putObject | PUT /ObjectName?partNumber=partNum&uploadId=UploadID | obs:object:putObject | obs:object:getObject<br>kms:cmk:create<br>kms:cmk:list<br>kms:cmk:createDataKey<br>kms:cmk:decryptDataKey |
| obs:object:deleteObject | POST /?delete | obs:object:deleteObject | functiongraph:function:invokeAsync<br>functiongraph:workflow:invoke<br>smn:topic:publish |
| obs:object:putObject | PUT /destinationObjectName | obs:object:putObject | obs:object:getObject<br>kms:cmk:create<br>kms:cmk:list<br>kms:cmk:createDataKey<br>kms:cmk:decryptDataKey<br>functiongraph:function:invokeAsync<br>functiongraph:workflow:invoke<br>smn:topic:publish |
| obs:bucket:listAllMyBuckets | GET / | obs:bucket:listAllMyBuckets |  |
| obs:object:putObject | PUT /ObjectName?truncate&length=Length | obs:object:putObject |  |
| obs:object:putObject | POST /ObjectName?append&position=Position | obs:object:putObject | kms:cmk:create<br>kms:cmk:list<br>kms:cmk:createDataKey<br>kms:cmk:decryptDataKey |
| obs:object:putObject | PUT /ObjectName?modify&position=Position | obs:object:putObject |  |
| obs:object:getObject | POST /ObjectName?name=Name&rename | obs:object:getObject | obs:object:putObject |
| obs:bucket:getBucketPublicAccessBlock | GET /?publicAccessBlock | obs:bucket:getBucketPublicAccessBlock |  |
| obs:bucket:putBucketPublicAccessBlock | PUT /?publicAccessBlock | obs:bucket:putBucketPublicAccessBlock |  |
| obs:bucket:deleteBucketPublicAccessBlock | DELETE /?publicAccessBlock | obs:bucket:deleteBucketPublicAccessBlock |  |
| obs:bucket:getBucketPolicyPublicStatus | GET /?policyStatus | obs:bucket:getBucketPolicyPublicStatus |  |
| obs:bucket:getBucketPublicStatus | GET /?bucketStatus | obs:bucket:getBucketPublicStatus |  |
