'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { Home, Users, DollarSign, LayoutDashboard, MoreHorizontal, CheckSquare, ClipboardList, Calendar } from 'lucide-react';
import { cn } from '@/lib/utils';

/** 导航项配置 */
interface NavItem {
  href: string;
  label: string;
  icon: React.ComponentType<{ className?: string }>;
}

const mainNavItems: NavItem[] = [
  { href: '/home', label: '小蝶', icon: Home },
  { href: '/customers', label: '客户', icon: Users },
  { href: '/commissions', label: '提成', icon: DollarSign },
  { href: '/dashboard', label: '看板', icon: LayoutDashboard },
];

const secondaryNavItems: NavItem[] = [
  { href: '/todos', label: '待办', icon: CheckSquare },
  { href: '/workbench', label: '流程中心', icon: ClipboardList },
  { href: '/schedule', label: '日程', icon: Calendar }, // will need to import
];

interface BottomTabNavProps {
  /** 当前显示"更多"子菜单 */
  showMore?: boolean;
  /** 更多菜单切换回调 */
  onToggleMore?: () => void;
  /** 自定义类名 */
  className?: string;
}

/**
 * 移动端底部标签导航
 *
 * 解决问题:
 * - 原先移动端仅靠 FloatingNav(FAB悬浮按钮)导航，发现率低
 * - 用户不知道可以点击 FAB 打开菜单
 *
 * 方案:
 * - 固定在屏幕底部的 5 个主入口 Tab + 1 个"更多"展开按钮
 * - "更多"展开后显示次级入口(待办/流程中心/日程)
 * - 使用与 Sidebar 一致的 active 状态样式(基于 CSS 变量)
 * - 仅在 sm 断点以下显示 (与 FloatingNav 互补)
 */
export function BottomTabNav({
  showMore = false,
  onToggleMore,
  className,
}: BottomTabNavProps) {
  const pathname = usePathname();

  const isActive = (href: string) => {
    if (pathname === href) return true;
    if (href === '/customers' && pathname?.startsWith('/customers/')) return true;
    return false;
  };

  return (
    <nav
      className={cn(
        'sm:hidden fixed bottom-0 left-0 right-0 z-[55]',
        'bg-popover/95 backdrop-blur-md border-t border-border',
        'px-2 pb-[env(safe-area-inset-bottom)]',
        className
      )}
    >
      {/* 主导航区 */}
      <div className="flex items-center justify-around">
        {mainNavItems.map((item) => {
          const Icon = item.icon;
          const active = isActive(item.href);
          return (
            <Link
              key={item.href}
              href={item.href}
              className={cn(
                'flex flex-col items-center justify-center py-1.5 px-2 min-w-[56px]',
                'transition-colors duration-150 rounded-lg',
                active
                  ? 'text-primary'
                  : 'text-muted-foreground hover:text-foreground'
              )}
            >
              <div
                className={cn(
                  'w-6 h-6 flex items-center justify-center rounded-full mb-0.5 transition-colors',
                  active && 'bg-primary/10'
                )}
              >
                <Icon className="w-[18px] h-[18px]" />
              </div>
              <span className={cn('text-[10px] leading-tight', active && 'font-medium')}>
                {item.label}
              </span>
            </Link>
          );
        })}

        {/* "更多"按钮 / 展开区 */}
        <div className="flex flex-col items-center justify-center py-1.5 px-2 min-w-[56px]">
          <button
            onClick={onToggleMore}
            className={cn(
              'flex flex-col items-center justify-center w-full transition-colors rounded-lg',
              showMore ? 'text-primary' : 'text-muted-foreground hover:text-foreground'
            )}
          >
            <div
              className={cn(
                'w-6 h-6 flex items-center justify-center rounded-full mb-0.5 transition-colors',
                showMore && 'bg-primary/10'
              )}
            >
              <MoreHorizontal className="w-[18px] h-[18px]" />
            </div>
            <span className={cn('text-[10px] leading-tight', showMore && 'font-medium')}>
              更多
            </span>
          </button>
        </div>
      </div>

      {/* 展开的更多子菜单 */}
      {showMore && (
        <div className="border-t border-border pt-1 pb-2 px-3 animate-in fade-in slide-in-from-bottom-2 duration-200">
          <div className="flex items-center justify-around">
            {secondaryNavItems.map((item) => {
              const Icon = item.icon;
              const active = isActive(item.href);
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  onClick={() => onToggleMore?.()}
                  className={cn(
                    'flex flex-col items-center py-1.5 px-3 min-w-[60px] rounded-lg transition-colors',
                    active ? 'text-primary' : 'text-muted-foreground hover:text-foreground'
                  )}
                >
                  <Icon className="w-[18px] h-[18px] mb-0.5" />
                  <span className={cn('text-[10px]', active && 'font-medium')}>{item.label}</span>
                </Link>
              );
            })}
          </div>
        </div>
      )}
    </nav>
  );
}
