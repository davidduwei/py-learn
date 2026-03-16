/**
 * 使用nodesjs 将指定目录下所有的sourcemap相关文件按照一样的层级剪切到另一个指定的目录下，如果该指定目录不存在就新建
 * @param sourceDir 源目录
 * @param targetDir 目标目录
 */

import * as fs from 'fs';
import * as path from 'path';

function moveSourceMapFiles(sourceDir: string, targetDir: string): void {
  // 检查源目录是否存在
  if (!fs.existsSync(sourceDir)) {
    console.error(`Source directory ${sourceDir} does not exist.`);
    return;
  }

  // 创建目标目录（如果不存在）
  if (!fs.existsSync(targetDir)) {
    fs.mkdirSync(targetDir, { recursive: true });
    console.log(`Created target directory: ${targetDir}`);
  }

  // 递归遍历源目录
  function traverseDirectory(currentDir: string): void {
    const files = fs.readdirSync(currentDir);

    for (const file of files) {
      const fullPath = path.join(currentDir, file);
      const stats = fs.statSync(fullPath);

      if (stats.isDirectory()) {
        // 递归处理子目录
        traverseDirectory(fullPath);
      } else if (stats.isFile() && file.endsWith('.map')) {
        // 处理sourcemap文件
        // 计算相对路径
        const relativePath = path.relative(sourceDir, fullPath);
        // 计算目标文件路径
        const targetPath = path.join(targetDir, relativePath);
        
        // 创建目标文件所在的目录（如果不存在）
        const targetFileDir = path.dirname(targetPath);
        if (!fs.existsSync(targetFileDir)) {
          fs.mkdirSync(targetFileDir, { recursive: true });
        }

        // 剪切文件（先复制再删除）
        console.log(`Moving ${fullPath} to ${targetPath}`);
        fs.copyFileSync(fullPath, targetPath);
        fs.unlinkSync(fullPath);
      }
    }
  }

  // 开始遍历
  traverseDirectory(sourceDir);
  console.log('Sourcemap files moved successfully!');
}

// 示例用法
// moveSourceMapFiles('./dist', './sourcemaps');

export default moveSourceMapFiles;
